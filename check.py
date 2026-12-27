"""Check the committed evidence as opposed to exporting fresh receipts."""
from pathlib import Path
import json
import hashlib
import subprocess
from replay import ROOT, PIN, QUERIES, BIN, require


def check(folder):
    image = ROOT / "files.v5"
    require(hashlib.sha256(image.read_bytes()).hexdigest() == PIN["sha256"], "Bad image")
    for path, query in zip(sorted((ROOT / "cards").glob("*.md")), QUERIES[1:] + QUERIES[:1], strict=True):
        bundle = folder / (path.stem + ".json")
        record = json.loads(bundle.read_text())["receipt"]
        require(record["query"] == query and record["hitCount"] == 1
                and record["match"] == "all", "Wrong query for " + path.name)
        for op in ("verify", "cite"):
            cmd = [BIN / "knolo", "receipt", op, bundle, "--pack", image]
            value = json.loads(subprocess.check_output(cmd, timeout=30))
            require(value == json.loads(bundle.with_suffix("." + op).read_text()), "Output drift")
            if op == "verify":
                require(value["ok"] and value["decision"] == "allow" and
                        value["integrity"] == "record-and-replay" and value["redactedCaller"]
                        and value["receiptId"] == record["receiptId"], "Unexpected receipt")
            else:
                require(value["bundleSha256"] == "sha256-" + hashlib.sha256(bundle.read_bytes()).hexdigest()
                        and value["pack"]["stateRoot"] == PIN["stateRoot"]
                        and value["pack"]["byteSha256"] == PIN["sha256"], "Wrong citation")
        print("verified", path.stem, record["receiptId"])


if __name__ == "__main__":
    check(ROOT / "proofs")
