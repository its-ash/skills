#!/usr/bin/env bash
# server-security-audit/scripts/collect_server_audit.sh
# Strictly READ-ONLY Linux security telemetry collector with Spotlighting boundaries.
set -uo pipefail

WINDOW="24h"
MAX_LINES=40

while [[ $# -gt 0 ]]; do
  case "$1" in
    --window) WINDOW="${2:-24h}"; shift 2 ;;
    --max-lines) MAX_LINES="${2:-40}"; shift 2 ;;
    -h|--help)
      echo "Usage: $0 [--window 24h|7d] [--max-lines 40]"
      exit 0
      ;;
    *) echo "Unknown option: $1" >&2; exit 1 ;;
  esac
done

case "$WINDOW" in
  *h) SINCE="-${WINDOW%h} hours" ;;
  *d) SINCE="-${WINDOW%d} days" ;;
  *)  SINCE="-24 hours" ;;
esac

# Strip ASCII control chars (except newline/tab) and neutralize delimiter spoofing
sanitize_stream() {
  tr -d '\000-\010\013-\037\177' \
    | sed 's/<<<UNTRUSTED_LOG_TELEMETRY/[ESCAPED_DELIMITER]/g'
}

begin_untrusted() {
  echo "<<<UNTRUSTED_LOG_TELEMETRY_BEGIN section=\"$1\">>>"
}

end_untrusted() {
  echo "<<<UNTRUSTED_LOG_TELEMETRY_END section=\"$1\">>>"
}

echo "=== HOST_METADATA ==="
echo "timestamp_utc=$(date -u +%Y-%m-%dT%H:%M:%SZ)"
echo "hostname=$(hostname -f 2>/dev/null || hostname)"
echo "kernel=$(uname -r)"
echo "uid=$(id -u) user=$(id -un) groups=$(id -Gn)"
if [[ -r /etc/os-release ]]; then
  grep -E '^(ID|VERSION_ID|PRETTY_NAME)=' /etc/os-release
fi

echo ""
echo "=== LOGGING_BACKEND_AND_OPTIONAL_TOOLS ==="
HAS_JOURNALCTL="no"; command -v journalctl >/dev/null 2>&1 && HAS_JOURNALCTL="yes"
HAS_AUTH_LOG="no"; [[ -r /var/log/auth.log ]] && HAS_AUTH_LOG="yes"
HAS_SECURE_LOG="no"; [[ -r /var/log/secure ]] && HAS_SECURE_LOG="yes"
echo "journalctl=$HAS_JOURNALCTL auth_log=$HAS_AUTH_LOG secure_log=$HAS_SECURE_LOG window=$WINDOW"
for tool in trivy lynis cscli fail2ban-client ausearch aureport rkhunter needrestart dnf apt-get; do
  if command -v "$tool" >/dev/null 2>&1; then
    echo "tool_${tool}=installed"
  else
    echo "tool_${tool}=absent"
  fi
done

fetch_auth_logs() {
  if [[ "$HAS_JOURNALCTL" == "yes" ]]; then
    journalctl --no-pager --since "$SINCE" -u ssh -u sshd -t sshd -t sudo -t su 2>/dev/null || true
  elif [[ "$HAS_AUTH_LOG" == "yes" ]]; then
    tail -n 20000 /var/log/auth.log 2>/dev/null || true
  elif [[ "$HAS_SECURE_LOG" == "yes" ]]; then
    tail -n 20000 /var/log/secure 2>/dev/null || true
  fi
}

AUTH_TMP="$(mktemp)"
trap 'rm -f "$AUTH_TMP"' EXIT
fetch_auth_logs > "$AUTH_TMP"
AUTH_COUNT="$(wc -l < "$AUTH_TMP" | tr -d ' ')"

echo ""
echo "=== AUTH_AND_BRUTE_FORCE_SUMMARY (lines_scanned=$AUTH_COUNT) ==="
begin_untrusted "auth_brute_force"
{
  echo "--- Top Source IPs with Failed SSH Logins ---"
  grep -E 'Failed password|Invalid user|Disconnected from authenticating user' "$AUTH_TMP" \
    | grep -oE '([0-9]{1,3}\.){3}[0-9]{1,3}' \
    | sort | uniq -c | sort -rn | head -n 15 || echo "(none)"

  echo "--- Top Targeted Invalid/Failed Usernames ---"
  grep -E 'Invalid user |Failed password for (invalid user )?' "$AUTH_TMP" \
    | sed -nE 's/.*(Invalid user |Failed password for (invalid user )?)([^ ]+).*/\3/p' \
    | sort | uniq -c | sort -rn | head -n 15 || echo "(none)"

  echo "--- Accepted SSH Logins (Recent $MAX_LINES) ---"
  grep -E 'Accepted (password|publickey|keyboard-interactive)' "$AUTH_TMP" \
    | tail -n "$MAX_LINES" || echo "(none)"
} | sanitize_stream
end_untrusted "auth_brute_force"

echo ""
echo "=== SUDO_ACTIVITY_AND_SUDOERS_AUDIT ==="
begin_untrusted "sudo_telemetry"
{
  echo "--- Recent sudo Events & Failures (Recent $MAX_LINES) ---"
  grep -E 'sudo(\[[0-9]+\])?:' "$AUTH_TMP" \
    | grep -E 'COMMAND=|authentication failure|NOT in sudoers|incorrect password' \
    | tail -n "$MAX_LINES" || echo "(none)"

  echo "--- Sudoers High-Risk Directives (NOPASSWD / Wildcards / ALL) ---"
  if [[ -r /etc/sudoers ]]; then
    grep -HnEv '^\s*(#|$)' /etc/sudoers /etc/sudoers.d/* 2>/dev/null \
      | grep -E 'NOPASSWD|\*|ALL=\(ALL' || echo "(none matched)"
  else
    echo "PERMISSION_NOTE: Cannot read /etc/sudoers directly (requires root or pinned sudo collector)."
  fi
} | sanitize_stream
end_untrusted "sudo_telemetry"

echo ""
echo "=== ACCOUNTS_AND_SSH_HARDENING ==="
echo "--- UID 0 Accounts ---"
awk -F: '($3 == 0) {print $1 ":" $3 ":" $7}' /etc/passwd 2>/dev/null

echo "--- Effective SSH Hardening Checks (CIS 5.1.16 / 5.1.20) ---"
if command -v sshd >/dev/null 2>&1 && sshd -T >/dev/null 2>&1; then
  sshd -T 2>/dev/null | grep -iE '^(permitrootlogin|passwordauthentication|maxauthtries|pubkeyauthentication|x11forwarding|allowusers|allowgroups) '
else
  grep -hriE '^\s*(PermitRootLogin|PasswordAuthentication|MaxAuthTries|PubkeyAuthentication|X11Forwarding)\b' \
    /etc/ssh/sshd_config /etc/ssh/sshd_config.d/*.conf 2>/dev/null || echo "PERMISSION_NOTE: sshd_config unreadable"
fi

echo ""
echo "=== PENDING_SECURITY_UPDATES_AND_REBOOT ==="
if command -v apt-get >/dev/null 2>&1; then
  SEC_UPDATES="$(apt-get -s upgrade 2>/dev/null | grep '^Inst' | grep -i security || true)"
  SEC_COUNT="$(printf '%s\n' "$SEC_UPDATES" | grep -c '^Inst' || true)"
  echo "pkg_manager=apt pending_security_count=$SEC_COUNT"
  printf '%s\n' "$SEC_UPDATES" | head -n 25
  if [[ -f /var/run/reboot-required ]]; then
    echo "reboot_required=yes"
    cat /var/run/reboot-required.pkgs 2>/dev/null | head -n 15
  else
    echo "reboot_required=no"
  fi
  systemctl is-active apt-daily-upgrade.timer 2>/dev/null | sed 's/^/unattended_upgrades_timer=/' || true
elif command -v dnf >/dev/null 2>&1; then
  DNF_OUT="$(dnf -q check-update --security 2>/dev/null)"
  DNF_RC=$?
  # dnf check-update returns 100 when updates exist, 0 when none, 1 on error
  if [[ $DNF_RC -eq 100 ]]; then
    echo "pkg_manager=dnf pending_security_status=updates_available"
    printf '%s\n' "$DNF_OUT" | head -n 30
  elif [[ $DNF_RC -eq 0 ]]; then
    echo "pkg_manager=dnf pending_security_status=none"
  else
    echo "pkg_manager=dnf pending_security_status=error_or_unregistered rc=$DNF_RC"
  fi
  if command -v needs-restarting >/dev/null 2>&1; then
    needs-restarting -r >/dev/null 2>&1
    [[ $? -eq 1 ]] && echo "reboot_required=yes" || echo "reboot_required=no"
  fi
  systemctl is-active dnf-automatic.timer dnf-automatic-install.timer 2>/dev/null | head -n 1 | sed 's/^/dnf_automatic_timer=/' || true
fi

echo ""
echo "=== NETWORK_LISTENERS_AND_PERSISTENCE ==="
echo "--- Listening TCP/UDP Sockets ---"
ss -tlnup 2>/dev/null | head -n 40 || netstat -tlnup 2>/dev/null | head -n 40

echo "--- /etc/ld.so.preload Check ---"
if [[ -s /etc/ld.so.preload ]]; then
  echo "ALERT: /etc/ld.so.preload is non-empty:"
  cat /etc/ld.so.preload 2>/dev/null | sanitize_stream
else
  echo "ld_so_preload=empty_or_absent"
fi

echo "--- Recently Modified Systemd Units (Last 14 Days) ---"
find /etc/systemd/system -maxdepth 2 -type f -mtime -14 2>/dev/null | head -n 20 || true

echo "--- Root & System Cron Entries ---"
begin_untrusted "cron_persistence"
{
  ls -la /etc/cron.d /etc/cron.daily 2>/dev/null | head -n 25
  grep -HnEv '^\s*(#|$)' /etc/crontab /etc/cron.d/* 2>/dev/null | head -n 25 || true
} | sanitize_stream
end_untrusted "cron_persistence"

echo ""
echo "=== INTRUSION_PREVENTION_STATUS ==="
if command -v fail2ban-client >/dev/null 2>&1; then
  fail2ban-client status sshd 2>/dev/null | sanitize_stream || echo "fail2ban_sshd=unreadable_or_inactive"
fi
if command -v cscli >/dev/null 2>&1; then
  cscli alerts list 2>/dev/null | head -n 20 | sanitize_stream || echo "crowdsec_alerts=unreadable_or_inactive"
fi
