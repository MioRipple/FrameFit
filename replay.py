"""Run the public files image through a private, disposable stdio mount."""
import json
from pathlib import Path
from subprocess import Popen, PIPE, run
from tempfile import TemporaryDirectory
from itertools import count
import sys

ROOT = Path(__file__).resolve().parent
BIN = ROOT / "node_modules" / ".bin"
PIN = json.loads((ROOT / "pin.json").read_text())
QUERIES = ["split rails", "bounds intake", "cover geometry", "shared crop window", "quantization gate"]


def require(check, why):
    if not check:
        raise ValueError(why)


def collect(tmp):
    image = tmp / "files.v5"
    image.write_bytes((ROOT / "files.v5").read_bytes())
    cfg = tmp / "mount.json"
    mount = dict(PIN, id="files", path=str(image), agents=["box"],
                 policyPath=str(ROOT / "policy.json"), principal="box:reader")
    cfg.write_text(json.dumps(dict(agentId="box", auditDir=str(tmp / "audit"), mounts=[mount])))
    with Popen([BIN / "knolo-mcp", "--config", cfg], stdin=PIPE, stdout=PIPE, text=True) as proc:
        ids = count(1)

        def rpc(method, notify=False, **params):
            req = dict(jsonrpc="2.0", method=method, params=params)
            if not notify:
                req["id"] = next(ids)
            print(json.dumps(req), file=proc.stdin, flush=True)
            if not notify:
                reply = json.loads(proc.stdout.readline())
                require(reply["id"] == req["id"], "Unexpected response")
                return reply["result"]

        def tool(name, **args):
            answer = rpc("tools/call", name="knolo_" + name, arguments=args)
            require(not answer.get("isError"), name)
            return json.loads(answer["content"][0]["text"])

        rpc("initialize", protocolVersion="2025-06-18", capabilities={},
            clientInfo=dict(name="FrameFit", version="1.0"))
        rpc("notifications/initialized", notify=True)
        require(tool("status")["mounts"][0]["status"] == "ready", "Not ready")
        v = tool("verify")["results"][0]
        require(v["valid"] and v["byteSha256"] == PIN["sha256"]
                and v["stateRoot"] == PIN["stateRoot"], "Pin mismatch")
        cards = sorted((ROOT / "cards").glob("*.md"))
        require(len(cards) == 5, "Expected five cards")
        for query, card in zip(QUERIES, cards[-1:] + cards[:-1]):
            result = tool("search", query=query, imageIds=["files"])
            hit, = result["hits"]
            receipt, = result["receipts"]
            require(hit["match"] == "all" and hit["stateRoot"] == PIN["stateRoot"]
                    and hit["receiptId"] == receipt["receiptId"], "Wrong hit or receipt")
            full = tool("get", **{k: hit[k] for k in ("imageId", "objectId", "stateRoot")})
            source, content = full["content"].split("\n\n", 1)
            require(source.splitlines()[0] == "source: cards/" + card.name and
                    content.strip() == card.read_text(encoding="utf-8").strip(), "Source drift")
            print(query, "->", card.name, hit["objectId"])
            bundle = tmp / (card.stem + ".json")
            run([BIN / "knolo", "receipt", "export", hit["receiptId"], "--config", cfg,
                 "--out", bundle, "--redact"], check=True, stdout=PIPE, timeout=30)
            for op in ["verify", "cite"]:
                output = run([BIN / "knolo", "receipt", op, bundle, "--pack", image],
                             check=True, stdout=PIPE, timeout=30).stdout
                (tmp / (card.stem + "." + op)).write_bytes(output)
        require(not tool("search", query="unlistedquasar")["hits"], "Unexpected match")
        proc.stdin.close()
        require(proc.wait(timeout=10) == 0, "Server failed")
    print("PASS: five full reads, five exported and verified citations, one miss")


if __name__ == "__main__":
    with TemporaryDirectory() as d:
        tmp = Path(d)
        collect(tmp)
        if len(sys.argv) == 2:
            target = Path(sys.argv[1])
            target.mkdir(exist_ok=False)
            for path in tmp.glob("0*.*"):
                (target / path.name).write_bytes(path.read_bytes())
