#!/usr/bin/env bash
# Sanity check for luci-i18n-tailscale-community-ru layout (no router required).
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"

required=(
	Makefile
	Makefile.build
	LICENSE
	NOTICE
	README.md
	README.ru.md
	README.de.md
	po/ru/tailscale.po
	root/etc/uci-defaults/50-luci-i18n-tailscale-community-ru
	scripts/build-lmo.sh
	scripts/build-apk-mkpkg.sh
	scripts/generate-po.py
	scripts/stage-docs.sh
)

for path in "${required[@]}"; do
	[ -e "$ROOT/$path" ] || {
		echo "missing: $path" >&2
		exit 1
	}
done

grep -q 'msgid "Tailscale"' "$ROOT/po/ru/tailscale.po" || {
	echo "po: missing Tailscale msgid" >&2
	exit 1
}

grep -q 'Language: ru' "$ROOT/po/ru/tailscale.po" || {
	echo "po: Language: ru not set" >&2
	exit 1
}

echo "OK: structure check passed"
