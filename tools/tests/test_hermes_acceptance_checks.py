"""The Hermes candidate test's added checks (wizard-os#1817): the fake model's MCP apps and memory call, the
judges for real routes and cost per turn, the default apps it plays, and the receipt's pros and cons note."""
import importlib.util
import io
import json
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parents[1] / "acceptance" / "hermes"
REPO = Path(__file__).resolve().parents[2]


def load(name):
    spec = importlib.util.spec_from_file_location("hs_" + name, HERE / f"{name}.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


fake = load("fake_model")
check = load("check")
receipt = load("receipt")
default_apps = load("default_apps")


def fn(name, props=None):
    return {"type": "function", "function": {"name": name, "parameters": {"type": "object", "properties": props or {}}}}


def args_of(call):
    return json.loads(call["function"]["arguments"])


class FakeModel(unittest.TestCase):
    def test_mcp_direct_tool(self):
        req = {"messages": [{"role": "user", "content": "HS-MCP wizard-claude"}],
               "tools": [fn("memory"), fn("mcp__wizard__wizard_claude__hs_ping")]}
        content, calls = fake.decide(req)
        self.assertEqual(content, "")
        self.assertEqual(calls[0]["function"]["name"], "mcp__wizard__wizard_claude__hs_ping")

    def test_mcp_through_the_tool_call_bridge(self):
        req = {"messages": [{"role": "user", "content": "HS-MCP secret-drop"}],
               "tools": [fn("tool_search"), fn("tool_call", {"calls": {"type": "array"}})]}
        _, calls = fake.decide(req)
        self.assertEqual(calls[0]["function"]["name"], "tool_call")
        self.assertEqual(args_of(calls[0]), {"calls": [{"name": "mcp__wizard__secret_drop__hs_ping", "arguments": {}}]})
        req["tools"] = [fn("tool_call", {"name": {"type": "string"}})]
        _, calls = fake.decide(req)
        self.assertEqual(args_of(calls[0])["name"], "mcp__wizard__secret_drop__hs_ping")

    def test_mcp_missing_and_result(self):
        self.assertEqual(fake.decide({"messages": [{"role": "user", "content": "HS-MCP files"}], "tools": []}),
                         ("MCP-MISSING files", None))
        req = {"messages": [{"role": "user", "content": "HS-MCP files"},
                            {"role": "tool", "content": json.dumps({"result": "PONG files"})}]}
        self.assertEqual(fake.decide(req), ("MCP-SAW PONG files", None))

    def test_memory_call_and_result(self):
        req = {"messages": [{"role": "user", "content": "HS-REMEMBER seed1"}], "tools": [fn("memory")]}
        _, calls = fake.decide(req)
        self.assertEqual(calls[0]["function"]["name"], "memory")
        self.assertEqual(args_of(calls[0])["action"], "add")
        self.assertIn("HS-MEMORY seed1", args_of(calls[0])["content"])
        req["messages"].append({"role": "tool", "content": '{"success": true}'})
        self.assertEqual(fake.decide(req), ("MEMORY-SAVED seed1", None))
        self.assertEqual(fake.decide({"messages": req["messages"][:1], "tools": []}), ("MEMORY-TOOL-MISSING", None))

    def test_existing_markers_unchanged(self):
        self.assertEqual(fake.decide({"messages": [{"role": "user", "content": "HS-ECHO t1"}]}), ("ECHO t1", None))
        self.assertEqual(fake.decide({"messages": [{"role": "user", "content": check.ROUTE_ASK}]}), ("HS-ROUTE-OK", None))
        _, calls = fake.decide({"messages": [{"role": "user", "content": "HS-DELEGATE h1"}]})
        self.assertEqual(calls[0]["function"]["name"], "delegate_task")
        child = {"messages": [{"role": "user", "content": "HS-DELEGATE h1"},
                              {"role": "tool", "content": "CHILD-RESULT h1"}]}
        self.assertEqual(fake.decide(child), ("PARENT-SAW CHILD-RESULT h1", None))

    def test_mcp_server_answers_like_an_app(self):
        sent = []

        class H(fake.H):
            def __init__(self):
                self.wfile = io.BytesIO()

            def send_response(self, code):
                sent.append(code)

            def send_header(self, *a):
                pass

            def end_headers(self):
                pass

        with tempfile.TemporaryDirectory() as d:
            fake.MCP_LOG = str(Path(d) / "mcp.jsonl")
            h = H()
            h.mcp("files", {"jsonrpc": "2.0", "id": 1, "method": "tools/list"})
            self.assertEqual(json.loads(h.wfile.getvalue())["result"]["tools"][0]["name"], "hs_ping")
            h = H()
            h.mcp("files", {"jsonrpc": "2.0", "id": 2, "method": "tools/call", "params": {"name": "hs_ping"}})
            self.assertEqual(json.loads(h.wfile.getvalue())["result"]["content"][0]["text"], "PONG files")
            H().mcp("files", {"jsonrpc": "2.0", "method": "notifications/initialized"})
            self.assertEqual(sent[-1], 202)
            self.assertEqual(len(Path(fake.MCP_LOG).read_text().splitlines()), 3)


class Judges(unittest.TestCase):
    def routes_file(self, routes):
        f = tempfile.NamedTemporaryFile("w", suffix=".json", delete=False)
        json.dump({"routes": routes}, f)
        f.close()
        self.addCleanup(Path(f.name).unlink)
        return f.name

    def test_routes_need_a_claude_and_a_chatgpt_route(self):
        claude = {"name": "Claude", "kind": "claude", "provider": "claude-subscription", "model": "claude-opus"}
        gpt = {"name": "ChatGPT", "kind": "chatgpt", "provider": "openai-codex", "model": "gpt-5"}
        ok, missing, failed = check.judge_routes([claude], [{"name": "Claude", "ok": True}])
        self.assertEqual((ok, missing), (False, ["chatgpt"]))
        ok, _, failed = check.judge_routes([claude, gpt], [{"name": "Claude", "ok": True}, {"name": "ChatGPT", "ok": False}])
        self.assertEqual((ok, failed), (False, ["ChatGPT"]))
        self.assertTrue(check.judge_routes([claude, gpt], [{"name": "Claude", "ok": True}, {"name": "ChatGPT", "ok": True}])[0])
        self.assertEqual(check.load_routes(self.routes_file([claude, gpt]))[1]["provider"], "openai-codex")
        self.assertEqual(check.load_routes(""), [])

    def test_routes_file_is_checked(self):
        with self.assertRaises(ValueError):
            check.load_routes(self.routes_file([{"name": "x", "kind": "gemini", "provider": "p", "model": "m"}]))
        with self.assertRaises(ValueError):
            check.load_routes(self.routes_file([{"name": "x", "kind": "claude", "provider": "p", "model": "m",
                                                 "files": [{"host": "/a", "data": "../escape"}]}]))

    def test_cost_limit(self):
        self.assertEqual(check.judge_cost(1000, 1250), (True, 1.25))
        self.assertFalse(check.judge_cost(1000, 1300)[0])
        self.assertEqual(check.judge_cost(0, 1000), (False, None))

    def test_apps_json_shape(self):
        reg = check.apps_json(["wizard-claude"])
        self.assertEqual(reg["apps"][0]["mcp"]["url"], "http://hs-fake:18080/mcp/wizard-claude")
        self.assertEqual(reg["apps"][0]["status"], "running")
        self.assertEqual(check.tool_prefix("wizard-claude"), "wizard_claude")
        self.assertIn("mcp_servers:\n  wizard:\n    url: http://hs-was:8787/wizard/mcp", check.CONFIG)
        self.assertEqual(len(check.CHECKS), 11)

    def test_default_apps_are_the_stable_release_apps(self):
        apps = default_apps.default_apps(REPO / "releases")
        self.assertTrue(apps)
        self.assertFalse({"wizard-ux", "wizard-agent-service", "hermes-agent"} & set(apps))


class Receipt(unittest.TestCase):
    def results(self, **over):
        checks = [{"check": c, "pass": True, "status": "pass", "detail": "ok"} for c in check.CHECKS]
        checks[7] = {"check": check.CHECKS[7], "pass": False, "status": "not-run", "detail": "not run: no logins"}
        r = {"checks": checks, "expected_checks": check.CHECKS, "was_image": "w", "ux_image": "u", "started": "s"}
        r.update(over)
        return r

    def test_receipt_opens_with_pros_and_cons_and_marks_not_run(self):
        text, ok = receipt.receipt(self.results(), "cand", "from", "vm", "host")
        self.assertFalse(ok)
        self.assertTrue(text.split("\n")[2].startswith(receipt.PROS_CONS_HEADING))
        self.assertIn(receipt.STUB, text)
        self.assertIn("- NOT RUN — A real chat works on each Claude and each ChatGPT route", text)
        text, _ = receipt.receipt(self.results(), "c", "f", "v", "h", note="- Pros: faster.\n- Cons: none known.")
        self.assertNotIn(receipt.STUB, text)
        self.assertIn("- Pros: faster.", text)

    def test_all_pass_and_missing_checks(self):
        r = self.results()
        r["checks"][7] = {"check": check.CHECKS[7], "pass": True, "status": "pass", "detail": "replied"}
        self.assertTrue(receipt.receipt(r, "c", "f", "v", "h")[1])
        r["checks"] = r["checks"][:5]
        text, ok = receipt.receipt(r, "c", "f", "v", "h")
        self.assertFalse(ok)
        self.assertIn(f"- FAIL — {check.CHECKS[5]}: did not run", text)


# Records written before wizard-os#1817 asked for the pros and cons note.
BEFORE_1817 = {"hermes-candidates-2026-11-03.md", "hermes-fork-v0.22.7-compaction.md", "hermes-fork-v0.23.6.md",
               "hermes-update-stable.md", "hermes-v0.21.6.md", "hermes-v0.23.3.md", "hermes-v0.23.6.md",
               "hermes-v2026.9.24.md"}


class AcceptanceRecords(unittest.TestCase):
    def test_every_new_hermes_record_opens_with_written_pros_and_cons(self):
        for p in sorted((REPO / "docs" / "acceptance").glob("hermes-*.md")):
            if p.name in BEFORE_1817:
                continue
            with self.subTest(record=p.name):
                text = p.read_text()
                first = next((l for l in text.splitlines() if l.startswith("## ")), "")
                self.assertEqual(first, receipt.PROS_CONS_HEADING, "the record opens with the pros and cons note")
                section = text.split(receipt.PROS_CONS_HEADING, 1)[1].split("\n## ", 1)[0]
                self.assertIn("- Pros:", section)
                self.assertIn("- Cons:", section)
                self.assertNotIn(receipt.STUB, section, "write the pros and cons before filing the record")


if __name__ == "__main__":
    unittest.main()
