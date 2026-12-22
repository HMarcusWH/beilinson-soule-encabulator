"""Minimal stdio MCP client for a full Encabulator 2 installation (MCP 0.4.0 or later).

Sends one request at a time (the server runs at most two workers). Point ENCABULATOR_MCP_JSON at the
generated .mcp-local/mcp.json, then:  python3 -I roadmap/mcp_client.py calls.json
where calls.json is [[tool, {arguments}], ...]. Prints structuredContent (or the typed error) per call.
"""
import json
import os
import subprocess
import sys
import tempfile

ENTRY = json.load(open(os.environ.get("ENCABULATOR_MCP_JSON", "../Riemann-Encabulator-2/.mcp-local/mcp.json")))["mcpServers"]["encabulator"]
META = {"io.modelcontextprotocol/protocolVersion": "2026-07-28",
        "io.modelcontextprotocol/clientCapabilities": {}}


def call(pairs, timeout=600):
    # One request in flight at a time: the server runs at most two workers.
    env = {k: v for k, v in os.environ.items() if not k.startswith("ENCABULATOR_")}
    replies = {}
    with tempfile.TemporaryDirectory() as work:
        proc = subprocess.Popen([ENTRY["command"], *ENTRY["args"]], cwd=work, env=env,
                                stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True)
        for i, (name, args) in enumerate(pairs):
            proc.stdin.write(json.dumps(dict(jsonrpc="2.0", id=i, method="tools/call",
                                             params=dict(name=name, arguments=args, _meta=META))) + "\n")
            proc.stdin.flush()
            r = json.loads(proc.stdout.readline())
            replies[r["id"]] = r
        proc.stdin.close()
        proc.wait(timeout=timeout)
    results = []
    for i in range(len(pairs)):
        r = replies[i]
        if "error" in r:
            results.append({"rpc_error": r["error"]})
        else:
            res = r["result"]
            results.append({"isError": res.get("isError", False), **(res.get("structuredContent") or {})})
    return results


if __name__ == "__main__":
    pairs = json.load(open(sys.argv[1]))
    for (name, _), res in zip(pairs, call(pairs)):
        print(f"### {name}")
        print(json.dumps(res, indent=None)[:4000])
