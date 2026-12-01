# Installed upgrade 0.3.464 → 0.3.500 (wizard-app-manager#1208)

Automatic Stable boxes went from 0.3.464 straight to 0.3.500: the App Manager mirror never carried the 0.3.483 Stable
(its mirror PR, wizard-app-manager#1175, stopped on a review finding), while `promotions/0.3.500.json` records the
upgrade test 0.3.483 → 0.3.500. This is that missing path, run after the promotion with the release train's own rig
(`tools/acceptance/upgrade-rig/kvm_upgrade.py run --from 0.3.464 --to 0.3.500`, public mirror, both releases as
published) on a GitHub-hosted runner (2 vCPU / 6 GB guest; the rig's fixed text below says oscar-main):
https://github.com/humanitylabs-org/wizard-os/actions/runs/46563362460 (artifact `release-promote-report`).
Published promotion records never change, so `promotions/0.3.500.json` keeps its 0.3.483 entry and this file sits
next to it.

## Installed upgrade 0.3.464 → 0.3.500 on a disposable KVM guest

**Result: PASSED** (20261201T024849Z → 20261201T030259Z UTC)

**Rig.** Disposable KVM guest on oscar-main (Ubuntu 24.04 cloud image overlay, 4 vCPU, 8 GB, user-mode NAT, loopback-only SSH). Root stock Hermes (Hermes Agent v0.23.5 (2026.9.24) · stable · local a428f5344f77) from the official installer (`--skip-setup`) + `hermes gateway install`; Tailscale joined to a local headscale with a pre-auth key (stands in for the owner's approval); a test-only `tailscale` wrapper simulates HTTPS turned on. Headscale has no Serve, so installs end box-only. Nothing ran on a real box. Upgrade release base: public mirror. os.sh sha256 `f5767059cc449fee…`.

- Install 0.3.464 (public command, agent-run, `WIZARD_STRICT=1`): done in 536 s; release.json 0.3.464 pinned.
- Upgrade to 0.3.500: done in 199 s; release.json 0.3.500 pinned, 27 checks, 0 failed.
- Hermes config.yaml/.env/SOUL.md: identical (config.yaml `aa2c48d3…`, .env `8f68a668…`, SOUL.md `36c1f5a2…`).
- After: Hermes API /health 200, gateway active, shell 302, `wizard doctor` FAIL 0, `wam doctor` FAIL 0.
- Maintenance helper: root before, root after.

<details><summary>Containers after the upgrade</summary>

```
browser_wizardapps-browser-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-01T02:55:11.831662977Z
browser_wizardapps-browser-engine-1 sha256:0dc9356ce1428962cddcf938dab712a8c56de79adc326f9138298f13df440071 2026-12-01T02:55:11.605216035Z
files_wizardapps-files-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-01T02:53:38.87891256Z
files_wizardapps-files-engine-1 sha256:a469ea076d4a1b4b1d86a41d130f2f536cd9da996a2b1fb39c0d7635f9d89b9a 2026-12-01T02:53:38.696709431Z
notifications_wizardapps-notifications-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-01T02:55:40.758786228Z
notifications_wizardapps-notifications-engine-1 sha256:4c599cf0818965782f93f652bd843e92714992e84d6b88ad17713dc0951cda1f 2026-12-01T02:55:41.925411435Z
runtipi sha256:230b5149f375d30bd7519b9035c4cbb4fff1b165c76fc4bbe49f14d565a8775e 2026-12-01T02:59:10.019690826Z
runtipi-db sha256:c0e9c0e9bac7e4c1834b698217a03ee5c708de30d313c84a506972de0e24b059 2026-12-01T02:50:06.881002668Z
runtipi-queue sha256:a6b49ed79df2bc842eb3df93bdf5250d1abed236350b3e4560932e805253946c 2026-12-01T02:50:07.107422897Z
runtipi-reverse-proxy sha256:4cda3393930dceff030e144b46260e96e1337c9cfaa4fed81c90cb8f4d498f57 2026-12-01T02:50:27.851844896Z
runtipi-wizard-release-index-1 sha256:230b5149f375d30bd7519b9035c4cbb4fff1b165c76fc4bbe49f14d565a8775e 2026-12-01T02:59:06.020577094Z
secret-drop_wizardapps-secret-drop-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-01T02:55:24.214563436Z
secret-drop_wizardapps-secret-drop-engine-1 sha256:29ebc6a7846e6036afc471dc6ddcee31a9cac3a0ce8f00d59cd1186c80c03302 2026-12-01T02:55:24.011688626Z
transcriber_wizardapps-transcriber-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-01T02:53:25.504619253Z
transcriber_wizardapps-transcriber-engine-1 sha256:2163775b6df5e451a71200e8f675fed68dbd8ab184fc604453d549e486f22fd2 2026-12-01T02:53:25.272998129Z
wizard-agent-service_wizardapps-wizard-agent-service-1 sha256:d87d6b9a44cf59c658fa859a1ce0a3ce2c62185dafc34499abf28c1b23dfab76 2026-12-01T03:01:06.924013895Z
wizard-chatgpt_wizardapps-wizard-chatgpt-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-01T02:54:27.986616489Z
wizard-chatgpt_wizardapps-wizard-chatgpt-engine-1 sha256:629c29911e68b2088e43ccdd21c0c8d57841eb021bc7951bbf9e2e2087e40924 2026-12-01T02:54:27.579609476Z
wizard-claude_wizardapps-wizard-claude-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-01T02:54:53.733949231Z
wizard-claude_wizardapps-wizard-claude-engine-1 sha256:bb4812461d21852967e3d89187c66c89e8c45a82878dbf81ad6972d7eef83ee1 2026-12-01T02:54:53.463766465Z
wizard-connection-router_wizardapps-wizard-connection-router-1 sha256:71e9721efc3904c76862b83613d6e88a1c5edff26432152f3727073fde417ecf 2026-12-01T02:56:37.332832907Z
wizard-ux_wizardapps-wizard-ux-1 sha256:f10950d31a168536802059741eacc021a7866cbbe47a464361dba6f30e86e149 2026-12-01T03:00:59.757909906Z
wizard-voice-service_wizardapps-wizard-voice-service-1 sha256:a279274949c03bd8fe244f083f727e41f51d7040e58a48288089621f5ab27e89 2026-12-01T02:56:17.425743947Z
```
</details>
