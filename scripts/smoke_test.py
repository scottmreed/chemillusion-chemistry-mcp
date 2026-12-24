#!/usr/bin/env python3
"""Smoke test for the ChemIllusion chemistry MCP server.

Standard library only. Runs the same steps as the marketplace reviewer instructions
in README.md: connect, list tools and resources, call a few tools, read a skill.

    python3 scripts/smoke_test.py                       # hosted server
    python3 scripts/smoke_test.py http://127.0.0.1:8000/mcp/marketplace/mcp
    python3 scripts/smoke_test.py https://chemillusion.com/mcp/gemini/mcp --gemini

``--gemini`` checks the Google Connected Apps rules instead of reading a skill: no
skill tools or skill resources, and no tool description that names another tool.

Exit code 0 when every step passes.
"""
from __future__ import annotations

import json
import re
import sys
import urllib.error
import urllib.request

DEFAULT_URL = "https://chemillusion.com/mcp/marketplace/mcp"
PROTOCOL = "2025-06-18"


class Client:
    def __init__(self, url: str):
        self.url = url
        self.session = None
        self.next_id = 1

    def _post(self, payload: dict) -> tuple[int, dict | None]:
        headers = {
            "Content-Type": "application/json",
            "Accept": "application/json, text/event-stream",
            "User-Agent": "chemillusion-mcp-smoke-test/1.0",
        }
        if self.session:
            headers["Mcp-Session-Id"] = self.session
            headers["MCP-Protocol-Version"] = PROTOCOL
        req = urllib.request.Request(self.url, data=json.dumps(payload).encode(), headers=headers,
                                     method="POST")
        try:
            # The URL is chosen by whoever runs this script locally, never by a remote caller.
            # nosemgrep: python.lang.security.audit.dynamic-urllib-use-detected.dynamic-urllib-use-detected
            with urllib.request.urlopen(req, timeout=60) as resp:
                status, body = resp.status, resp.read().decode()
                sid = resp.headers.get("Mcp-Session-Id")
                ctype = resp.headers.get("Content-Type", "")
        except urllib.error.HTTPError as err:
            status, body, sid = err.code, err.read().decode(), None
            ctype = err.headers.get("Content-Type", "")
        if sid and not self.session:
            self.session = sid
        if not body.strip():
            return status, None
        if ctype.startswith("text/event-stream"):  # Streamable HTTP may answer as SSE
            body = next(line[5:] for line in body.splitlines() if line.startswith("data:"))
        return status, json.loads(body)

    def request(self, method: str, params: dict | None = None) -> dict:
        payload = {"jsonrpc": "2.0", "id": self.next_id, "method": method}
        self.next_id += 1
        if params is not None:
            payload["params"] = params
        status, body = self._post(payload)
        if status != 200 or body is None or "error" in body:
            raise RuntimeError(f"{method}: HTTP {status}: {json.dumps(body)[:300]}")
        return body["result"]

    def notify(self, method: str) -> None:
        self._post({"jsonrpc": "2.0", "method": method})

    def call(self, name: str, arguments: dict) -> dict:
        return self.request("tools/call", {"name": name, "arguments": arguments})


def text_of(result: dict) -> str:
    return " ".join(c.get("text", "") for c in result.get("content", []) if c.get("type") == "text")


def main() -> int:
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    gemini = "--gemini" in sys.argv[1:]
    url = args[0] if args else DEFAULT_URL
    c = Client(url)
    failures = 0

    def step(label, fn):
        nonlocal failures
        try:
            detail = fn()
            print(f"PASS  {label}" + (f" — {detail}" if detail else ""))
        except Exception as exc:  # noqa: BLE001 - report every step
            failures += 1
            print(f"FAIL  {label} — {exc}")

    def initialize():
        info = c.request("initialize", {"protocolVersion": PROTOCOL, "capabilities": {},
                                        "clientInfo": {"name": "smoke-test", "version": "1.0"}})
        c.notify("notifications/initialized")
        return info["serverInfo"]["name"]

    step(f"initialize {url}", initialize)

    tools = {}

    def list_tools():
        tools.update({t["name"]: t for t in c.request("tools/list")["tools"]})
        assert "render_molecule" in tools, "render_molecule missing"
        additions = {
            "describe_structure", "molar_mass_from_formula", "predict_nmr_spectrum",
            "solve_nmr_structure", "lookup_reaction_thermochemistry",
            "analyze_bli_kinetics", "analyze_itc_titration",
        }
        if gemini:
            assert not additions.intersection(tools), "unexpected Gemini inventory change"
        else:
            assert not additions.difference(tools), f"missing tools: {sorted(additions.difference(tools))}"
            assert "animate_mechanism" in tools
            for name in additions:
                assert tools[name]["annotations"]["readOnlyHint"] is True, name
        return f"{len(tools)} tools"

    step("tools/list", list_tools)

    def list_resources():
        uris = [r["uri"] for r in c.request("resources/list")["resources"]]
        skills = [u for u in uris if u.startswith("skill://")]
        if gemini:
            assert not skills, f"Gemini must not serve skill resources: {skills}"
            return "no skill resources"
        assert skills, "no skill:// resources"
        return f"{len(skills)} skills"

    step("resources/list", list_resources)

    def gemini_rules():
        banned = {"list_chemistry_skills", "read_chemistry_skill", "save_nmr_analysis"} & set(tools)
        assert not banned, f"tools not allowed on Gemini: {sorted(banned)}"
        offenders = []
        for name, tool in tools.items():
            props = set((tool.get("inputSchema") or {}).get("properties") or {})
            text = tool.get("description") or ""
            for other in set(tools) - {name} - props:
                if re.search(rf"\b{re.escape(other)}\b", text):
                    offenders.append(f"{name} -> {other}")
        assert not offenders, f"descriptions name other tools: {offenders}"
        return "no skill tools; descriptions are self-contained"

    if gemini:
        step("Gemini policy rules", gemini_rules)

    def validate_good():
        out = c.call("validate_smiles", {"smiles": "CN1C=NC2=C1C(=O)N(C(=O)N2C)C"})
        assert not out.get("isError") and '"valid": true' in text_of(out), text_of(out)[:200]
        return "caffeine is valid"

    step("validate_smiles (caffeine)", validate_good)

    def validate_bad():
        out = c.call("validate_smiles", {"smiles": "C1CC(("})
        assert '"valid": false' in text_of(out) or out.get("isError"), text_of(out)[:200]
        return "invalid input refused"

    step("validate_smiles (invalid input)", validate_bad)

    def render():
        out = c.call("render_molecule", {"smiles": "CN1C=NC2=C1C(=O)N(C(=O)N2C)C"})
        assert not out.get("isError"), text_of(out)[:200]
        kinds = sorted({part.get("type") for part in out.get("content", [])})
        return f"content: {', '.join(kinds)}"

    step("render_molecule (caffeine)", render)

    def newman():
        out = c.call("render_newman_projection",
                     {"front_top": "CH3", "back_top": "CH3", "dihedral_degrees": 180})
        assert not out.get("isError"), text_of(out)[:200]
        assert any(p.get("type") == "image" for p in out.get("content", [])), text_of(out)[:200]
        return "butane C2-C3, anti"

    step("render_newman_projection (butane)", newman)

    def search():
        out = c.call("search_mechanism_animations", {"query": "SN2"})
        count = (out.get("structuredContent") or {}).get("count")
        assert not out.get("isError") and type(count) is int and count >= 0, text_of(out)[:200]
        return f"{count} reviewed result(s)"

    step("search_mechanism_animations (SN2)", search)

    def skill():
        out = c.call("read_chemistry_skill", {"name": "molecule-visualization"})
        assert "molecule-visualization" in text_of(out), text_of(out)[:200]
        data = c.request("resources/read",
                         {"uri": "skill://chemillusion/molecule-visualization/SKILL.md"})
        return f"{len(data['contents'][0]['text'])} chars"

    if not gemini:
        step("read a skill (tool and resource)", skill)

        def exercise(name, arguments):
            out = c.call(name, arguments)
            assert not out.get("isError") and text_of(out), text_of(out)[:200]
            if name == "molar_mass_from_formula":
                assert "18.015" in text_of(out), text_of(out)[:200]
            if name.startswith("analyze_"):
                data = out.get("structuredContent") or {}
                assert data.get("schema") == "chemillusion.instrument_result/1", str(data)[:200]
                assert data.get("model_interpretations"), "no fit returned"

        for name, arguments in {
            "molar_mass_from_formula": {"formula": "H2O"},
            "describe_structure": {"smiles": "CCO"},
            "predict_nmr_spectrum": {"smiles": "CCO"},
            "solve_nmr_structure": {
                "peaks": [
                    {"center_ppm": 1.25, "integration": 3, "multiplicity": "t"},
                    {"center_ppm": 2.04, "integration": 3, "multiplicity": "s"},
                    {"center_ppm": 4.12, "integration": 2, "multiplicity": "q"},
                ],
                "candidates": ["CCOC(=O)C"],
            },
            "lookup_reaction_thermochemistry": {"reaction_smiles": "C=C.[H][H]>>CC"},
            "analyze_bli_kinetics": {"sample": "octet_r8"},
            "analyze_itc_titration": {"sample": "peaq_apj"},
        }.items():
            step(name, lambda name=name, arguments=arguments: exercise(name, arguments))

    print(f"\n{'All steps passed.' if not failures else f'{failures} step(s) failed.'}")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
