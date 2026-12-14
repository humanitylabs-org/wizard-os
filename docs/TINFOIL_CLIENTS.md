# Tinfoil clients: every WizardOS Tinfoil call verifies the enclave

[wizard-os#1623](https://github.com/humanitylabs-org/wizard-os/issues/1623). DECISIONS #118 counts Tinfoil as private
(not a cloud service) only through a client that verifies Tinfoil's enclave before it sends anything. Plain HTTPS to
a Tinfoil host checks nothing: TLS proves the host name, not what runs behind it. So every Tinfoil call in WizardOS,
core or app, goes through one of three shipped attesting clients, and a call that cannot be verified fails closed
(no fallback to an unverified or readable provider). Nothing depends on a hand-installed proxy.

## The three attesting clients

1. **The Tinfoil app** (`wizard-tinfoil`, official `tinfoil` SDK, pinned): the standard path. Callers on the box use
   its box-only `POST /api/infer` (ai-connection/2, with the gateway's grant key: the Agent Service, the Connection
   Router) or its `/v1` gateway (a per-app box token the owner's page links: Messenger, Search, Troubleshooter).
   Private agents use its ciphertext relay (DECISIONS #66).
2. **Tinfoil's SDK inside an app** (`tinfoil` for Python or JavaScript), for apps that hold their own key and need
   something the Tinfoil app does not serve (live audio).
3. **The pinned `ghcr.io/tinfoilsh/tinfoil-proxy` sidecar** in the app's own compose (never on the host).

## Inventory (14 Dec 2026, every org repo)

| Where | Client | Verifies |
|---|---|---|
| wizard-tinfoil: agent chat model, `/api/infer`, private-agent relay | official SDK | yes |
| wizard-agent-service: private and restricted agents | `agent-<id>-tinfoil` proxy sidecar | yes |
| wizard-agent-service: result reader, alert triage, auto tags, private routing, orb router | Tinfoil app `/api/infer` + grant (was: any `fast_router`, bare Tinfoil or loopback counted as private) | yes, since wizard-agent-service#951 |
| wizard-agent-service: AI Look up | Tinfoil app `/api/infer` + grant | yes |
| wizard-messenger: Catch me up, transcript formatting | Tinfoil app link `/v1` (was: plain HTTPS with the install-form key) | yes, since wizard-messenger#790 |
| wizard-search: overviews, translate, read image | Tinfoil app link `/v1` (was: also an operator `TINFOIL_PROXY_URL`) | yes, since Search 0.3.20 |
| wizard-connectors: private model | official SDK | yes |
| wizard-recorder: live words, summaries | `tinfoil` JS SDK | yes |
| outline: realtime | `tinfoil` JS SDK | yes |
| wizard-airlock, anarlog bridge, agent-private | `tinfoil-proxy` sidecar | yes |
| wizard-troubleshooter: Tinfoil engine | Tinfoil app | yes |
| wizard-translator: bake-off scripts (dev only) | official SDK (was: plain HTTPS) | yes, since wizard-translator#3 |
| wizard-voice-service: Tinfoil speech-to-text profile | a loopback proxy it does not ship; the app recipe has no Tinfoil key, so shipped installs never call Tinfoil (default: Transcriber) | fails closed without that proxy |
| wizard-ux `server.py` (loopback dev server; boxes route through the Agent Service) | `TINFOIL_PROXY_URL`, default loopback | fails closed without that proxy |
| wizard-lite | installs its own `tinfoil-proxy` | yes |

## Checked everywhere

The shared checker ([WIZARD_MD.md](../spec/WIZARD_MD.md) rule 18; `wam check`; the App Index) fails an app whose source
outside tests names a Tinfoil host, as a URL or a bare host. The Agent Service's `privateRouter()` counts only the
Tinfoil app's `/api/infer` route and tinfoil-proxy sidecars as private.
