#!/usr/bin/env python3
"""Generate po/ru/tailscale.po from upstream tailscale.js strings."""
from __future__ import annotations

import re
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "po" / "ru" / "tailscale.po"
UPSTREAM_URL = (
    "https://raw.githubusercontent.com/openwrt/luci/master/"
    "applications/luci-app-tailscale-community/htdocs/luci-static/resources/view/tailscale.js"
)

HEADER = """msgid ""
msgstr ""
"Project-Id-Version: luci-app-tailscale-community\\n"
"Report-Msgid-Bugs-To: https://github.com/nagual2/luci-i18n-tailscale-community-ru/issues\\n"
"PO-Revision-Date: 2026-06-07 12:00+0300\\n"
"Last-Translator: OpenWrt Community\\n"
"Language-Team: Russian\\n"
"Language: ru\\n"
"MIME-Version: 1.0\\n"
"Content-Type: text/plain; charset=UTF-8\\n"
"Content-Transfer-Encoding: 8bit\\n"
"Plural-Forms: nplurals=3; plural=(n%10==1 && n%100!=11 ? 0 : n%10>=2 && n%10<=4 && (n%100<10 || n%100>=20) ? 1 : 2);\\n"

"""

TRANSLATIONS: dict[str, str] = {
    "Enable Tailscale Service": "Включить сервис Tailscale",
    "Enable or disable the Tailscale service. When disabled, the service will be stopped and the process will be killed.": (
        "Включить или выключить сервис Tailscale. При выключении процесс будет остановлен."
    ),
    "Firewall Mode": "Режим firewall",
    "Select the firewall backend for Tailscale to use. Requires service restart to take effect.": (
        "Бэкенд firewall для Tailscale. Требуется перезапуск сервиса."
    ),
    "Accept Routes": "Принимать маршруты",
    "Allow accepting routes announced by other nodes.": "Разрешить приём маршрутов, объявленных другими узлами.",
    "Advertise Exit Node": "Объявлять Exit Node",
    "Declare this device as an Exit Node.": "Объявить это устройство Exit Node.",
    "Allow LAN Access": "Доступ к LAN",
    "When using the exit node, access to the local LAN is allowed.": (
        "При использовании exit node разрешён доступ к локальной LAN."
    ),
    "Enable Web Interface": "Веб-интерфейс Tailscale",
    "Expose a web interface on port 5252 for managing this node over Tailscale.": (
        "Открыть веб-интерфейс на порту 5252 для управления узлом через Tailscale."
    ),
    "Disable SNAT": "Отключить SNAT",
    "Disable Source NAT (SNAT) for traffic to advertised routes. Most users should leave this unchecked.": (
        "Отключить SNAT для трафика к объявленным маршрутам. Обычно оставляют выключенным."
    ),
    "Shields Up": "Shields Up",
    "When enabled, blocks all inbound connections from the Tailscale network.": (
        "Блокирует все входящие подключения из сети Tailscale."
    ),
    "Enable Tailscale SSH": "Tailscale SSH",
    "Allow connecting to this device through the SSH function of Tailscale.": (
        "Разрешить подключение к устройству через SSH Tailscale."
    ),
    "DNS Mode": "Режим DNS",
    "Controls how Tailscale DNS is handled.": "Управление DNS Tailscale.",
    "Disabled: system DNS only.": "Отключено: только системный DNS.",
    "MagicDNS: Tailscale overrides resolv.conf.": "MagicDNS: Tailscale переопределяет resolv.conf.",
    "OpenWrt Forward: MagicDNS via dnsmasq forwarding.(Only support ts.net)": (
        "OpenWrt Forward: MagicDNS через dnsmasq (только ts.net)."
    ),
    "Disabled": "Отключено",
    "OpenWrt Forward": "OpenWrt Forward",
    "Enable Peer Relay": "Peer Relay",
    "Enable this device as a Peer Relay server. Requires a public IP and an UDP port open on the router.": (
        "Использовать устройство как Peer Relay. Нужен публичный IP и открытый UDP-порт."
    ),
    "Daemon MTU": "MTU демона",
    "Set a custom MTU for the Tailscale daemon. Leave blank to use the default value.": (
        "Пользовательский MTU для tailscaled. Пусто — значение по умолчанию."
    ),
    "(Experimental) Reduce Memory Usage": "(Эксперимент) Снизить использование RAM",
    "Enabling this option can reduce memory usage, but it may sacrifice some performance (set GOGC=10).": (
        "Снижает потребление памяти, но может ухудшить производительность (GOGC=10)."
    ),
    "N/A": "н/д",
    "Now": "Сейчас",
    "Invalid Date": "Неверная дата",
    "Just now": "Только что",
    "ago": "назад",
    "minute": "минуту",
    "minutes": "минут",
    "hour": "час",
    "hours": "часов",
    "day": "день",
    "days": "дней",
    "Error reading cached DERP region map: %s": "Ошибка чтения кэша карты DERP: %s",
    "Unknown error": "Неизвестная ошибка",
    "Error caching DERP region map: %s": "Ошибка кэширования карты DERP: %s",
    "Error fetching DERP region map: %s": "Ошибка загрузки карты DERP: %s",
    "Collecting data ...": "Сбор данных…",
    "Tailscale Health Check: %s": "Проверка состояния Tailscale: %s",
    "Service Status": "Состояние сервиса",
    "TAILSCALE NOT FOUND": "TAILSCALE НЕ НАЙДЕН",
    "LOGGED OUT": "НЕ АВТОРИЗОВАН",
    "Please use the login button in the settings below to authenticate.": (
        "Используйте кнопку входа в настройках ниже для авторизации."
    ),
    "NOT RUNNING": "НЕ ЗАПУЩЕН",
    "RUNNING": "РАБОТАЕТ",
    "Version": "Версия",
    "TUN Mode": "Режим TUN",
    "Enabled": "Включено",
    "Tailscale IPv4": "Tailscale IPv4",
    "Tailscale IPv6": "Tailscale IPv6",
    "Tailnet Name": "Имя tailnet",
    "Tailscale status error": "Ошибка статуса Tailscale",
    "No peer devices found.": "Узлы не найдены.",
    "Status": "Статус",
    "Hostname": "Имя хоста",
    "Tailscale IP": "IP Tailscale",
    "OS": "ОС",
    "Connection Info": "Подключение",
    "RX": "Приём",
    "TX": "Передача",
    "Last Seen": "Последний раз",
    "Exit Node": "Exit Node",
    "Online": "В сети",
    "Offline": "Не в сети",
    "Tailscale": "Tailscale",
    "Tailscale is a mesh VPN solution that makes it easy to connect your devices securely. This configuration page allows you to manage Tailscale settings on your OpenWrt device.": (
        "Tailscale — mesh VPN для безопасного соединения устройств. "
        "Эта страница управляет настройками Tailscale на OpenWrt."
    ),
    "General Settings": "Общие настройки",
    "Peer Relay Port": "Порт Peer Relay",
    "UDP port for the Peer Relay service. Open this port on your router firewall/NAT.": (
        "UDP-порт Peer Relay. Откройте его в firewall/NAT роутера."
    ),
    "Select an exit node from the list. If enabled, Allow LAN Access is enabled implicitly.": (
        "Выберите exit node из списка. При выборе доступ к LAN включается автоматически."
    ),
    "None": "Нет",
    "Advertise Routes": "Объявлять маршруты",
    "Advertise subnet routes behind this device. Select from the detected subnets below or enter custom routes (comma-separated).": (
        "Объявлять подсети за этим устройством. Выберите из списка или введите вручную (через запятую)."
    ),
    "Auto Configure Firewall": "Автонастройка firewall",
    "Essential configuration for Subnet Routing (Site-to-Site) and Exit Node features.": (
        "Базовая настройка для Subnet Routing (Site-to-Site) и Exit Node."
    ),
    "It automatically creates the tailscale interface, sets up firewall zones for LAN <-> Tailscale forwarding,": (
        "Создаёт интерфейс tailscale, зоны firewall для LAN ↔ Tailscale,"
    ),
    "and enables Masquerading and MSS Clamping (MTU fix) to ensure stable connections.": (
        "включает masquerading и MSS clamping (MTU fix) для стабильных соединений."
    ),
    "Firewall configuration applied.": "Настройка firewall применена.",
    "Failed to configure firewall: %s": "Не удалось настроить firewall: %s",
    "How to enable Site-to-Site?": "Как включить Site-to-Site?",
    '1. Select "Accept Routes" (to access remote devices).': (
        '1. Включите «Принимать маршруты» (доступ к удалённым устройствам).'
    ),
    '2. In "Advertise Routes", select your local subnet (to allow remote devices to access this LAN).': (
        '2. В «Объявлять маршруты» укажите локальную подсеть (доступ к этой LAN извне).'
    ),
    '3. Click "Auto Configure Firewall" (to allow traffic forwarding).': (
        '3. Нажмите «Автонастройка firewall» (разрешить форвардинг).'
    ),
    '[Important] Log in to the Tailscale admin console and manually enable "Subnet Routes" for this device.': (
        '[Важно] В админ-консоли Tailscale вручную включите «Subnet Routes» для этого устройства.'
    ),
    "Account Settings": "Учётная запись",
    "Login": "Войти",
    "Click to get a login URL for this device.": "Получить URL для входа на этом устройстве.",
    "If the timeout is displayed, you can refresh the page and click Login again.": (
        "При таймауте обновите страницу и нажмите «Войти» снова."
    ),
    "Custom Login Server": "Свой сервер входа",
    "Optional: Specify a custom control server URL (e.g., a Headscale instance, %s).": (
        "Необязательно: URL control server (например Headscale, %s)."
    ),
    "Leave blank for default Tailscale control plane.": "Пусто — стандартный control plane Tailscale.",
    "Custom Login Server Auth Key": "Auth Key для своего сервера",
    "Optional: Specify an authentication key for the custom control server. Leave blank if not required.": (
        "Необязательно: ключ авторизации для своего control server."
    ),
    "If you are using custom login server but not providing an Auth Key, will redirect to the login page without pre-filling the key.": (
        "Без Auth Key откроется страница входа без предзаполненного ключа."
    ),
    "Logout": "Выйти",
    "Click to Log out account on this device.": "Выйти из учётной записи на этом устройстве.",
    "Disconnect from Tailscale and expire current node key.": (
        "Отключиться от Tailscale и аннулировать ключ узла."
    ),
    "Could not open a new tab. Please check if your browser or an extension blocked the pop-up.": (
        "Не удалось открыть вкладку. Проверьте блокировку всплывающих окон."
    ),
    "Tailscale Login": "Вход в Tailscale",
    "Requesting Tailscale login URL... Please wait.": "Запрос URL входа Tailscale… Подождите.",
    "This can take up to 30 seconds.": "Это может занять до 30 секунд.",
    "Requesting Login URL...": "Запрос URL входа…",
    "Please wait.": "Подождите.",
    "Error": "Ошибка",
    "Failed to get login URL. You may close this tab.": "Не удалось получить URL входа. Закройте вкладку.",
    "Failed to get login URL: Invalid response from server.": "Не удалось получить URL входа: неверный ответ сервера.",
    "Failed to get login URL: %s": "Не удалось получить URL входа: %s",
    "Are you sure you want to log out?": "Выйти из Tailscale?",
    "This will disconnect this device from your Tailnet and require you to re-authenticate.": (
        "Устройство отключится от tailnet; потребуется повторная авторизация."
    ),
    "Cancel": "Отмена",
    "Logging out...": "Выход…",
    "Successfully logged out.": "Выход выполнен.",
    "Logout failed: %s": "Ошибка выхода: %s",
    "Confirm Logout": "Подтверждение выхода",
    "Devices List": "Список устройств",
    "Daemon Settings": "Настройки демона",
}


def fetch_upstream() -> str:
    with urllib.request.urlopen(UPSTREAM_URL, timeout=60) as resp:
        return resp.read().decode("utf-8")


def extract_strings(text: str) -> list[str]:
    patterns = [
        re.compile(r"_\(\s*'((?:\\'|[^'])*)'\s*\)"),
        re.compile(r"_\(\s*'((?:\\'|[^'])*)'\s*\.format"),
    ]
    seen: list[str] = []
    for pat in patterns:
        for match in pat.finditer(text):
            value = match.group(1).replace("\\'", "'")
            if value not in seen:
                seen.append(value)
    for extra in ("minute", "minutes", "hour", "hours", "day", "days"):
        if extra not in seen:
            seen.append(extra)
    return seen


def po_escape(value: str) -> str:
    return value.replace("\\", "\\\\").replace('"', '\\"')


def main() -> int:
    text = fetch_upstream()
    strings = extract_strings(text)
    missing = [s for s in strings if s not in TRANSLATIONS]
    if missing:
        print("Missing translations:", file=sys.stderr)
        for item in missing:
            print(f"  - {item}", file=sys.stderr)
        return 1

    OUT.parent.mkdir(parents=True, exist_ok=True)
    lines = [HEADER.rstrip(), ""]
    for msgid in strings:
        lines.append(f'msgid "{po_escape(msgid)}"')
        lines.append(f'msgstr "{po_escape(TRANSLATIONS[msgid])}"')
        lines.append("")
    OUT.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"Wrote {OUT} ({len(strings)} strings)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
