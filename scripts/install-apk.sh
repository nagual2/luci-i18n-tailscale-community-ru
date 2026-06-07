#!/usr/bin/env bash
# Install built luci-i18n-tailscale-community-ru .apk on a router (OpenWrt 25.12+ apk).
# Usage: ROUTER=root@192.168.56.1 ./scripts/install-apk.sh [path/to/*.apk]
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
ROUTER="${ROUTER:-root@192.168.56.1}"
APK="${1:-$(ls -1 "$ROOT"/dist/luci-i18n-tailscale-community-ru-*.apk 2>/dev/null | sort -V | tail -1)}"

[ -n "$APK" ] && [ -f "$APK" ] || {
	echo "No apk found. Build first: make -f Makefile.build apk" >&2
	exit 1
}

echo "Uploading $APK to $ROUTER:/tmp/"
scp -O "$APK" "$ROUTER:/tmp/luci-i18n-tailscale-community-ru.apk"
ssh "$ROUTER" 'apk add --allow-untrusted /tmp/luci-i18n-tailscale-community-ru.apk && rm -f /tmp/luci-i18n-tailscale-community-ru.apk'
echo "Installed. Set LuCI language to Russian and reload the admin UI."
