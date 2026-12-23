#!/usr/bin/env bash
# Hermes stable-candidate test (docs/HERMES_STABLE.md, step 2): one fresh Lima VM on Thales, stock Hermes
# images pinned by digest, the pinned Wizard Agent Service and shell, and a deterministic fake model.
#
#   tools/acceptance/hermes/run.sh <candidate image@digest> <current pin image@digest>
#
# Env: WIZARD_WORK_ROOT (the work disk; required unless WORK is set), WORK (default
# $WIZARD_WORK_ROOT/wizard-os/hermes-stable), WAS_IMAGE, UX_IMAGE, FAKE_IMAGE (all by
# digest), KEEP_VM=1 to leave the VM running, APPS (installed app ids, comma separated; default: the default apps
# of the For everyone release in releases/stable), ROUTES (a JSON file under $WORK with the owner's real Claude and
# ChatGPT routes, see README.md; never in the repo), PROS_CONS (a Markdown file with the WizardOS pros and cons
# note the receipt opens with). Writes $WORK/runs/<UTC stamp>/{results.json,RECEIPT.md,evidence/}.
# To wait for Thales' shared heavy-worker lock first: CANDIDATE=... FROM=... WIZARD_WORK_ROOT=... locked.py Images are fetched on the host and side-loaded,
# digest-checked, because GHCR blob downloads fail inside the vz guest (TLS "bad record MAC").
set -euo pipefail
export PATH=/opt/homebrew/bin:$PATH
HERE=$(cd "$(dirname "$0")" && pwd)
CANDIDATE=${1:-${CANDIDATE:?candidate image@sha256:...}}
FROM=${2:-${FROM:?current pin image@sha256:...}}
WORK=${WORK:-${WIZARD_WORK_ROOT:?set WIZARD_WORK_ROOT to the work disk}/wizard-os/hermes-stable}
WAS_IMAGE=${WAS_IMAGE:-ghcr.io/humanitylabs-org/wizard-agent-service@sha256:cb92d01c5656e89f8280e54f6972bc486de3d04f1e50203e00c8acf0d8bb0389}
UX_IMAGE=${UX_IMAGE:-ghcr.io/humanitylabs-org/wizard-ux@sha256:c60920e7da9fadbc7d9c322c26df6068c9fa505eb30cf1cf6e9829268acfebec}
FAKE_IMAGE=${FAKE_IMAGE:-python@sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4}
APPS=${APPS:-$(python3 "$HERE/default_apps.py")}
ROUTES=${ROUTES:-}
PROS_CONS=${PROS_CONS:-}
STAMP=$(date -u +%Y%m%dT%H%M%SZ)
RUN=$WORK/runs/$STAMP
VM=hs-$(echo "$STAMP" | tr 'A-Z' 'a-z' | tr -cd 'a-z0-9' | tail -c 12)
export LIMA_HOME=$WORK/lima
mkdir -p "$RUN/harness" "$WORK/images" "$LIMA_HOME"
cp "$HERE"/{check.py,fake_model.py,fetch_image.py,render_lima.py,lima.yaml} "$RUN/harness/"
exec > >(tee -a "$RUN/run.log") 2>&1
echo "run $STAMP vm $VM candidate $CANDIDATE from $FROM"

# 1. Fetch every image on the host, digest-verified, into a shared cache.
tags=()
for ref in "$CANDIDATE" "$FROM" "$WAS_IMAGE" "$UX_IMAGE" "$FAKE_IMAGE"; do
  f="$WORK/images/$(echo "$ref" | tr '/:@' '___').tar"
  [ -s "$f" ] || python3 "$HERE/fetch_image.py" "$ref" "$f.part" > "$f.json"
  [ -s "$f.part" ] && mv "$f.part" "$f"
  tags+=("$(python3 -c 'import json,sys; print(json.load(open(sys.argv[1]))["tag"])' "$f.json")")
done
printf '%s\n' "${tags[@]}"

# 2. Fresh VM.
python3 "$RUN/harness/render_lima.py" "$WORK" "$RUN/harness/lima.rendered.yaml"
limactl create --tty=false --name "$VM" "$RUN/harness/lima.rendered.yaml"
cleanup() { [ "${KEEP_VM:-0}" = 1 ] || { limactl stop -f "$VM" >/dev/null 2>&1; limactl delete -f "$VM" >/dev/null 2>&1; }; }
trap cleanup EXIT
limactl start --tty=false "$VM"
vm() { limactl shell --workdir / "$VM" sudo "$@"; }
vm sh -c 'until docker info >/dev/null 2>&1; do sleep 2; done; docker version --format "docker {{.Server.Version}}"; uname -a'
for ref in "$CANDIDATE" "$FROM" "$WAS_IMAGE" "$UX_IMAGE" "$FAKE_IMAGE"; do
  vm docker load -i "$WORK/images/$(echo "$ref" | tr '/:@' '___').tar"
done

# 3. Checks (update from the current pin, run, roll back), then the receipt.
set +e
vm python3 "$RUN/harness/check.py" --image "${tags[0]}" --from-image "${tags[1]}" --was-image "${tags[2]}" \
  --ux-image "${tags[3]}" --fake-image "${tags[4]}" --out "$RUN" --apps "$APPS" ${ROUTES:+--routes "$ROUTES"}
rc=$?
set -e
python3 "$HERE/receipt.py" "$RUN" "$CANDIDATE" "$FROM" "$VM" "$(hostname)" ${PROS_CONS:+--pros-cons "$PROS_CONS"}
exit $rc
