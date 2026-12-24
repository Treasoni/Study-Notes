package AuditReview;
use strict;
use warnings;

# Scope reviews to the exact input stream, rule and locations. Never use a
# path prefix to exclude reference material from credential detection.
my %review = (
    'workspace/github-network-timeout-solution/sources/01_docs_npmjs_com.md' => [
        '11ffbaa1ea820e410cb8992f2ac8d445347fd4bf0b42b89c369786d3f14380fa',
        'example', 'private-key-material', 1124,
    ],
    'workspace/hermes-home-assistant/sources/HMS-src-hermes_cli_mcp_config.py' => [
        'ed063f602568e0cb7df73434e55508557577c6f42adaef491de74b29b624787a',
        'reference', 'sensitive-data-logging', 503,
    ],
    'workspace/xiaoya-fnos-deploy/sources/xiaoyaDev/all_in_one.sh' => [
        'e62bdccdf650fc316b680a6b3859a694fa4bb254c3a7ab7a9c155606a42b809c',
        'reference', 'world-writable-permissions',
        1048, 2191, 2198, 2247, 2334, 2377, 2420, 2517, 2543, 2564, 2601, 3087,
    ],
    # Offline review of archived GitHub image URLs. Never accept even the
    # identical old snapshot as a working-tree or staged change.
    'workspace/music-tag-web/_verify/i546.html' => [
        '7a0daa08a8acbbe18150bb945a09a55cb74a2ad6d4ff8bcf0d9d58291190fa93',
        'expired', 'json-web-token', 798, # 2026-09-14 UTC
    ],
    '.tmp_gh721.html' => [
        'ca782bbbe02ef58e0731f8f5557dcaf5ca5f8557610e9ab6016aa93a64673491',
        'expired', 'json-web-token', 815, 903, 904, # 2026-10-05 UTC
    ],
    'StudySystem/0-inbox/CodeGraph/raw/doc-01.md' => [
        '618ffd5b39135697d9a4f353d65d6fb22dabdc0a514be35735b7941dee34daa2',
        'expired', 'json-web-token', 41, # 2026-05-24 UTC
    ],
);

sub new {
    my ($class, $path, $scope) = @_;
    return unless exists $review{$path};
    my ($hash, $kind, $rule, @lines) = @{$review{$path}};
    return if $kind eq 'expired' && $scope ne "history:$path";
    require Digest::SHA;
    return bless {
        digest => Digest::SHA->new(256), hash => $hash, kind => $kind, rule => $rule,
        lines => { map { $_ => 1 } @lines }, pending => [],
    }, $class;
}

sub defer {
    my ($self, $line, $rule) = @_;
    return 0 unless $rule eq $self->{rule} && $self->{lines}{$line};
    push @{$self->{pending}}, "$line:$rule";
    return 1;
}

sub finish {
    my ($self, $label) = @_;
    return 0 unless @{$self->{pending}};
    # A changed file, binary boundary, or incomplete read requires fresh review.
    my $known = eof(STDIN) && $self->{digest}->hexdigest eq $self->{hash};
    my $scope = $known ? "reviewed-$self->{kind}-$label" : $label;
    print "$scope:$_\n" for @{$self->{pending}};
    return !$known;
}

1;
