"""Tinfoil only through an attesting client (wizard-os#1623; DECISIONS #118: Tinfoil is private only through a client
that verifies its enclave). A plain HTTPS call to a Tinfoil host checks nothing, so app source outside tests may not
name one; the Tinfoil app itself (provides private-inference) is the attesting client. Run directly or with unittest."""
import importlib.util
from pathlib import Path
import tempfile
import unittest
import yaml

ROOT = Path(__file__).resolve().parents[2]
spec = importlib.util.spec_from_file_location('checker', ROOT / 'tools/check_wizard_md.py')
assert spec is not None and spec.loader is not None
checker = importlib.util.module_from_spec(spec)
spec.loader.exec_module(checker)

RULE = 'Tinfoil only through the Tinfoil app or another attesting client (wizard-os#1623)'
DIRECT = "request = Request('https://inference.tinfoil.sh/v1/chat/completions', body)\n"


class TinfoilDirect(unittest.TestCase):
    def rule(self, files, provides=None):
        with tempfile.TemporaryDirectory() as t:
            p = Path(t)
            d = {'wizard': 0.2, 'id': 'tinfoil-test', 'type': 'service'}
            if provides is not None:
                d['provides'] = provides
            (p / 'wizard.md').write_text('---\n' + yaml.safe_dump(d) + '---\n')
            for rel, text in files.items():
                (p / rel).parent.mkdir(parents=True, exist_ok=True)
                (p / rel).write_text(text)
            return {name: (ok, detail) for name, ok, detail in checker.check(p)}[RULE]

    def test_direct_inference_call_fails_with_file_and_line(self):
        ok, detail = self.rule({'app/translation.py': 'import json\n' + DIRECT})
        self.assertFalse(ok)
        self.assertIn('app/translation.py:2 names inference.tinfoil.sh', detail)

    def test_any_tinfoil_host_and_js_and_shell_fail(self):
        for rel, text in [('server.mjs', "await fetch(`https://websearch.tinfoil.sh/search`)\n"),
                          ('run.sh', 'BASE_URL=${BASE_URL:-https://inference.tinfoil.sh/v1}\n'),
                          ('runtipi/config.json', '{"default": "http://inference.tinfoil.sh/v1"}\n')]:
            with self.subTest(rel=rel):
                self.assertFalse(self.rule({rel: text})[0])

    def test_a_bare_host_in_a_constant_template_or_env_default_fails(self):
        # The tester's cases: the host written without a scheme and joined later.
        for rel, text in [('server/alerts.mjs', "const HOSTS = new Set(['inference.tinfoil.sh'])\nfetch(`https://${host}/v1`)\n"),
                          ('app/llm.py', "BASE = os.environ.get('LLM_HOST', 'inference.tinfoil.sh')\nurl = 'https://' + BASE + '/v1'\n"),
                          ('app/notes.py', "# talks only to inference.tinfoil.sh\n")]:
            with self.subTest(rel=rel):
                ok, detail = self.rule({rel: text})
                self.assertFalse(ok)
                self.assertIn('names inference.tinfoil.sh', detail)

    def test_tinfoil_proxy_upstream_and_egress_allowlist_are_not_calls(self):
        self.assertTrue(self.rule({
            'ops/runtime.py': 'cmd = ["tinfoil-proxy", "--host", "websearch.tinfoil.sh", "--repo", "tinfoilsh/confidential-websearch"]\n',
            'ops/compose.yml': 'EGRESS_ALLOWLIST_HOSTS: ${EGRESS_ALLOWLIST_HOSTS:-api.openai.com inference.tinfoil.sh}\n',
            'app/m.py': "if host.endswith('.tinfoil.sh'): pass\n",
        })[0])

    def test_sdk_proxy_app_link_and_help_links_pass(self):
        self.assertTrue(self.rule({
            'app/private_model.py': 'from tinfoil import TinfoilAI\nclient = TinfoilAI(api_key=key)\n',
            'app/link.py': "TINFOIL_APP = 'http://wizard-tinfoil:18804'\n",
            'runtipi/docker-compose.yml': 'image: ghcr.io/tinfoilsh/tinfoil-proxy@sha256:abc\ncommand: [--host, websearch.tinfoil.sh, --allowed-host, app-tinfoil]\n',
            'app/help.py': "HINT = 'Make a key at https://dash.tinfoil.sh/?tab=api-keys, see https://docs.tinfoil.sh/sdk'\n",
        })[0])

    def test_lookalike_host_is_not_tinfoil(self):
        self.assertTrue(self.rule({'a.py': "URL = 'https://inference.tinfoil.sh.example.net/v1'\n"})[0])

    def test_tests_and_docs_may_name_it(self):
        self.assertTrue(self.rule({'tests/test_x.py': DIRECT, 'app/test_y.py': DIRECT, 'docs/notes.py': DIRECT})[0])

    def test_the_tinfoil_app_is_the_attesting_client(self):
        files = {'app/relay.py': "BUNDLE = b'{\"enclaveUrl\":\"https://inference.tinfoil.sh\"}'\n"}
        self.assertTrue(self.rule(files, provides=['ai-connection', 'tinfoil-api-key', 'private-inference'])[0])
        self.assertFalse(self.rule(files, provides=['ai-connection'])[0])


if __name__ == '__main__':
    unittest.main()
