use strict;
use warnings;
use FindBin;
use lib $FindBin::Bin;
use AuditReview;

my $label = 'input';
my $path = '';

while (@ARGV) {
    my $arg = shift @ARGV;
    if ($arg eq '--label') {
        die "missing value for --label\n" unless @ARGV;
        $label = shift @ARGV;
    }
    elsif ($arg eq '--path') {
        die "missing value for --path\n" unless @ARGV;
        $path = shift @ARGV;
    }
    else {
        die "unknown option: $arg\n";
    }
}

sub is_placeholder {
    my ($value) = @_;

    return 1 if $value eq '' || $value =~ /^\*+$/;
    return 1 if $value =~ /^(?:null|none|undefined|true|false)$/i;
    return 1 if $value =~ /^(?:your|replace|changeme|dummy|example|test|placeholder|redacted|not[-_]?set)(?:[-_].*)?$/i;
    return 1 if $value =~ /(?:^|[-_])(?:your|replace|example|fake|mock|placeholder|actual[-_]?key|x{4,})(?:[-_]|$)/i;
    return 1 if $value =~ /^sk-(?:proj-)?(?:x|-)+$/i;
    return 1 if $value =~ /^(?:\$\{?|\{\{|<|process\.env\b|os\.(?:environ|getenv)\b|getenv\b|config\.|settings\.|env\.)/i;
    return 1 if $value =~ /^[A-Z][A-Z0-9_]{2,}$/;

    return 0;
}

sub is_config_like_path {
    return 1 if $path eq '';

    my ($name) = $path =~ m{([^/]+)$};
    return 1 if $name =~ /^\.env(?:\..+)?$/i;
    return 1 if $name =~ /\.(?:json|ya?ml|toml|ini|cfg|conf|properties)$/i;
    return 1 if $name =~ /(?:secret|credential|config|settings)/i;

    return 0;
}

my $secret_suffix = qr/(?:api[_-]?key|secret|password|passwd|private[_-]?key|access[_-]?key|client[_-]?secret)/i;
my $secret_name = qr/
    (?:
        (?:$secret_suffix|[A-Za-z_][A-Za-z0-9_-]*$secret_suffix)[A-Za-z0-9_-]*
      |
        (?:token|(?:[A-Za-z_][A-Za-z0-9_-]*)?(?:auth|access|refresh|session|bearer|github|gitlab|slack|npm|stripe)[_-]?token)
    )
/ix;

my $found = 0;
my $line_number = 0;
my $review = AuditReview->new($path, $label);
my $config_like = is_config_like_path();

while (my $line = <STDIN>) {
    ++$line_number;
    last if index($line, "\0") >= 0;
    $review->{digest}->add($line) if $review;

    my @rules;

    push @rules, 'private-key-material'
        if $line =~ /-----BEGIN (?:[A-Z ]+ )?PRIVATE KEY-----/;
    while ($line =~ /\b(sk-[A-Za-z0-9_-]{16,})\b/g) {
        my ($value, $end) = ($1, $+[0]);
        next if is_placeholder($value);
        # Only full OpenSSH algorithm identifiers, including the domain.
        next if $value =~ /^sk-(?:ssh-ed25519|ecdsa-sha2-nistp256)(?:-cert-v01)?$/
            && substr($line, $end) =~ /^\@openssh\.com(?=[,\s]|\z)/;
        push @rules, 'openai-style-api-key';
        last;
    }
    if ($line =~ /\b(gh[pousr]_[A-Za-z0-9_]{30,}|github_pat_[A-Za-z0-9_]{22,})\b/ && !is_placeholder($1)) {
        push @rules, 'github-token';
    }
    push @rules, 'aws-access-key-id'
        if $line =~ /\bAKIA[0-9A-Z]{16}\b/;
    push @rules, 'google-api-key'
        if $line =~ /\bAIza[0-9A-Za-z_-]{35}\b/;
    if ($line =~ /\b(xox(?:b|p|a|r|s)-[0-9A-Za-z-]{10,})\b/ && !is_placeholder($1)) {
        push @rules, 'slack-token';
    }
    if ($line =~ /\b(glpat-[0-9A-Za-z_-]{20,})\b/ && !is_placeholder($1)) {
        push @rules, 'gitlab-token';
    }
    if ($line =~ /\b(npm_[A-Za-z0-9]{36})\b/ && !is_placeholder($1)) {
        push @rules, 'npm-token';
    }
    if ($line =~ /\b((?:sk|rk)_(?:live|test)_[A-Za-z0-9]{16,})\b/ && !is_placeholder($1)) {
        push @rules, 'stripe-secret-key';
    }
    push @rules, 'json-web-token'
        if $line =~ /\beyJ[A-Za-z0-9_-]{8,}\.[A-Za-z0-9_-]{8,}\.[A-Za-z0-9_-]{8,}\b/;

    pos($line) = 0;
    while ($config_like && $line =~ /\b($secret_name)\b\s*[:=]\s*(?:"([^"]*)"|'([^']*)'|([^\s,;\}\]\)#]+))/g) {
        my ($start, $bare, $offset) = ($-[0], defined $4, $-[4]);
        my $value = defined $2 ? $2 : defined $3 ? $3 : $4;
        # An unquoted C++ member assignment, including inline documentation.
        next if $bare && $path =~ /\.(?:cpp|cc|cxx|hpp|pl|md)$/i
            && $start && substr($line, $start - 1, 1) eq '.'
            && $value =~ /^m_[A-Za-z_]\w*\x60?$/;
        if ($bare && $path =~ /\.json$/i) {
            # Assignment examples embedded in JSON strings. A closing escaped
            # quote ends the field, not the rest of the line. Unknown values
            # remain reportable even if an example occurs on the same line.
            if ($value =~ /\A\\"([^"\\]*)\\"/) {
                my ($inner, $end) = ($1, $+[0]);
                pos($line) = $offset + $end;
                next if $inner =~ /\A(?:your|replace|placeholder|example|x{4,})(?:[-_].*)?\z/i;
            }
            # A URL with a literal ellipsis followed by Chinese punctuation
            # in a JSON description. STDIN is a byte stream (UTF-8).
            if ($start && substr($line, $start - 1, 1) =~ /[?&]/
                && $value =~ /\A\.\.\.(?:\xef\xbc\x89|\xe3\x80\x82|\xef\xbc\x8c)/) {
                pos($line) = $offset + 3;
                next;
            }
        }
        # Stop HTML query values at markup, then keep checking later fields.
        if ($bare && $path =~ /\.html?$/i && $start && substr($line, $start - 1, 1) =~ /[?&]/) {
            $value =~ s/[<>&"'].*//;
            pos($line) = $offset + length($value);
        }
        push @rules, 'named-secret-literal'
            if length($value) >= 16 && !is_placeholder($value);
    }

    my %seen;
    for my $rule (@rules) {
        next if $seen{$rule}++;
        next if $review && $review->defer($line_number, $rule);
        print "$label:$line_number:$rule\n";
        $found = 1;
    }
}

$found = 1 if $review && $review->finish($label);
exit($found ? 2 : 0);
