"""Local GitHub Release mirror for offline integration tests."""
import json
import sys
from pathlib import Path

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"src"))
from updates.releases import bundle


def publish(repo, directory):
    version = json.loads((repo/"package.json").read_bytes())["version"]
    tag = "v"+version
    info = bundle(repo,directory/tag)
    index = directory/"releases.json"
    records = json.loads(index.read_bytes()) if index.exists() else []
    records.append(dict(tag_name=tag,fixture_origin=str(repo),published_at="2026-01-01",draft=False,prerelease=False))
    index.write_text(json.dumps(records),encoding="utf8")
    return info


if __name__=="__main__":
    publish(Path.cwd(),Path(sys.argv[1]))
