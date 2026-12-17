"""Cloud switches (DECISIONS #118, wizard-os#1617): a switch that sends personal data to a cloud is off until the
owner turns it on. Fixture apps: a cloud switch defaulting on, adoption code writing it on (also through a constant,
the way Notifications' adopted_state_file() did), an ungated model feature. Run directly or with unittest."""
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

CLOUD = {'readable-inbox': {'sends': 'the text of every notification', 'to': 'the AI provider the router picks'}}
OFF = '''READABLE_SWITCH = "readable-inbox"
SWITCHES = [
    {"id": READABLE_SWITCH, "name": "Readable inbox",
     "description": "Rewritten (in plain words).",
     "default": False, "issues": ["humanitylabs-org/notifications#45"]},
    {"id": "compact", "name": "Compact", "default": True},
]

def post_switch(saved, body):
    saved[body["id"]] = bool(body["on"])
'''
GATE = 'cloud switches are off until the owner turns them on (DECISIONS #118)'
SHAPE = 'cloud switches declare sends and to'
MODELS = "model features are gated by a cloud switch or the owner's tap (DECISIONS #118)"
HOSTS = 'calls to cloud AI hosts are declared and gated (DECISIONS #118)'


class CloudSwitches(unittest.TestCase):
    def rules(self, cloud=CLOUD, files=None, models=None):
        with tempfile.TemporaryDirectory() as t:
            p = Path(t)
            d = {'wizard': 0.2, 'id': 'cloud-test', 'type': 'service'}
            sw = {'contract': 'wizard.app-switches/1', 'path': '/api/switches'}
            if cloud is not None:
                sw['cloud'] = cloud
            d['switches'] = sw
            if models is not None:
                d['requires'] = {'models': models}
            (p / 'wizard.md').write_text('---\n' + yaml.safe_dump(d) + '---\n')
            for rel, text in (files if files is not None else {'app/server.py': OFF}).items():
                (p / rel).parent.mkdir(parents=True, exist_ok=True)
                (p / rel).write_text(text)
            return {name: (ok, detail) for name, ok, detail in checker.check(p)}

    def test_off_by_default_passes(self):
        r = self.rules()
        self.assertTrue(r[SHAPE][0])
        self.assertTrue(r[GATE][0], r[GATE][1])

    def test_no_cloud_no_rule(self):
        r = self.rules(cloud=None)
        self.assertNotIn(GATE, r)
        self.assertNotIn(SHAPE, r)

    def test_default_on_fails(self):
        r = self.rules(files={'app/server.py': OFF.replace('"default": False', '"default": True')})
        self.assertFalse(r[GATE][0])
        self.assertIn('app/server.py:3 readable-inbox defaults on', r[GATE][1])

    def test_default_on_in_js_and_kwargs_fails(self):
        js = "export const SWITCHES = [{ id: 'readable-inbox', name: 'R', default: true, issues: [] }]\n"
        self.assertFalse(self.rules(files={'server/switches.mjs': js})[GATE][0])
        py = 'S = [Switch(id="readable-inbox", name="R", default=True)]\n'
        self.assertFalse(self.rules(files={'app/s.py': py})[GATE][0])

    def test_other_switch_default_on_is_not_blamed(self):
        r = self.rules()
        self.assertTrue(r[GATE][0])

    def test_adoption_writing_it_on_fails(self):
        adopt = OFF + '''
def adopted_state_file(sw):
    with open(sw, "w") as f:
        json.dump({"readable-inbox": True, "_tried": {"readable-inbox": True}}, f)
'''
        r = self.rules(files={'mcp/tools.py': adopt})
        self.assertFalse(r[GATE][0])
        self.assertIn('mcp/tools.py:14 writes readable-inbox on', r[GATE][1])

    def test_writes_through_a_constant_or_setter_fail(self):
        for line in ['saved[READABLE_SWITCH] = True', 'set_switch(READABLE_SWITCH, on=True)',
                     "migrate({READABLE_SWITCH: True})", 'set_switch("readable-inbox", True)']:
            with self.subTest(line=line):
                self.assertFalse(self.rules(files={'app/server.py': OFF + '\n' + line + '\n'})[GATE][0])

    def test_shipped_switches_json_on_fails(self):
        r = self.rules(files={'app/server.py': OFF, 'app/defaults/switches.json': '{"readable-inbox": true}'})
        self.assertFalse(r[GATE][0])

    def test_tests_may_turn_it_on(self):
        r = self.rules(files={'app/server.py': OFF, 'tests/test_x.py': 'set_switch("readable-inbox", on=True)\n',
                              'app/x.test.mjs': "flip('readable-inbox', true)\n"})
        self.assertTrue(r[GATE][0], r[GATE][1])

    def test_bad_shape_fails(self):
        for cloud in [{}, [], 'yes', {'readable-inbox': {'sends': 'x'}}, {'Bad Id': {'sends': 'x', 'to': 'y'}},
                      {'readable-inbox': {'sends': 'x', 'to': 'y', 'extra': 1}}]:
            with self.subTest(cloud=cloud):
                self.assertFalse(self.rules(cloud=cloud)[SHAPE][0])

    def test_model_feature_needs_a_gate(self):
        f = {'label': 'Rewrite', 'tier': 'standard', 'tested_on': 'claude-sonnet-5'}
        self.assertFalse(self.rules(models={'readable': f})[MODELS][0])
        self.assertFalse(self.rules(models={'readable': dict(f, switch='other')})[MODELS][0])
        self.assertTrue(self.rules(models={'readable': dict(f, switch='readable-inbox')})[MODELS][0])
        self.assertTrue(self.rules(cloud=None, models={'ask': dict(f, owner_asks=True)})[MODELS][0])
        self.assertFalse(self.rules(cloud=None, models={'ask': dict(f, private_data=True)})[MODELS][0])
        self.assertFalse(self.rules(cloud=None, models={'ask': dict(f, owner_asks='yes')})[MODELS][0])

    def test_no_models_no_rule(self):
        self.assertNotIn(MODELS, self.rules())

    def hosts(self, cloud_hosts=None, files=None):
        with tempfile.TemporaryDirectory() as t:
            p = Path(t)
            d = {'wizard': 0.2, 'id': 'cloud-test', 'type': 'service',
                 'switches': {'contract': 'wizard.app-switches/1', 'path': '/api/switches', 'cloud': CLOUD}}
            if cloud_hosts is not None:
                d['cloud_hosts'] = cloud_hosts
            (p / 'wizard.md').write_text('---\n' + yaml.safe_dump(d) + '---\n')
            for rel, text in (files or {}).items():
                (p / rel).parent.mkdir(parents=True, exist_ok=True)
                (p / rel).write_text(text)
            return {name: (ok, detail) for name, ok, detail in checker.check(p)}

    def test_direct_cloud_host_call_must_be_declared(self):
        call = {'app/summary.py': 'import x\nURL = "https://inference.tinfoil.sh/v1/chat/completions"\n'}
        r = self.hosts(files=call)
        self.assertFalse(r[HOSTS][0])
        self.assertIn('app/summary.py:2 calls inference.tinfoil.sh', r[HOSTS][1])
        r = self.hosts({'inference.tinfoil.sh': {'sends': 'the unread messages of a chat', 'owner_asks': True}}, call)
        self.assertTrue(r[HOSTS][0], r[HOSTS][1])
        r = self.hosts({'inference.tinfoil.sh': {'sends': 'notification text', 'switch': 'readable-inbox'}}, call)
        self.assertTrue(r[HOSTS][0], r[HOSTS][1])
        js = {'web/app.mjs': "await fetch('https://api.openai.com/v1/responses', {method: 'POST'})\n"}
        self.assertFalse(self.hosts(files=js)[HOSTS][0])

    def test_no_cloud_host_no_rule(self):
        r = self.hosts(files={'app/x.py': 'URL = "https://docs.tinfoil.sh/guides"  # api.openai.com.evil.example is not it\n',
                              'tests/test_x.py': 'URL = "https://api.anthropic.com/v1/messages"\n'})
        self.assertNotIn(HOSTS, r)

    def test_cloud_host_declaration_needs_sends_and_one_gate(self):
        call = {'app/x.py': 'URL = "https://api.anthropic.com/v1/messages"\n'}
        for bad in [{}, [], {'api.anthropic.com': {'owner_asks': True}},
                    {'api.anthropic.com': {'sends': 'x'}},
                    {'api.anthropic.com': {'sends': 'x', 'owner_asks': True, 'owner_route': True}},
                    {'api.anthropic.com': {'sends': 'x', 'switch': 'not-a-cloud-switch'}},
                    {'api.anthropic.com': {'sends': 'x', 'owner_asks': 'yes'}},
                    {'api.anthropic.com': {'sends': 'a\nb', 'owner_route': True}},
                    {'api.anthropic.com': {'sends': 'x', 'owner_route': True, 'extra': 1}}]:
            with self.subTest(bad=bad):
                self.assertFalse(self.hosts(bad, call)[HOSTS][0])
        self.assertTrue(self.hosts({'api.anthropic.com': {'sends': 'x', 'owner_route': True}}, call)[HOSTS][0])


if __name__ == '__main__':
    unittest.main()
