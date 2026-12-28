@REF:server-security-audit/telemetry-and-scanners
§DISTRO{
  Deb12+_minUbu(journald):{
    auth:`journalctl --since "-24h" -u ssh -u sshd`(¬`auth.log`;unit∈{ssh,sshd};req(`--since`));
    sudo:`journalctl --since "-24h" -t sudo`+`ausearch`;kern:`journalctl -k --since "-24h"`;
    patch:`apt-get -s upgrade | grep '^Inst' | grep -i security`;
    reboot:`[ -f /var/run/reboot-required ]`+`needrestart`
  };
  Deb11_Ubu(rsyslog):{
    auth:`/var/log/auth.log`;sudo:`/var/log/auth.log`(sudo:);kern:`/var/log/kern.log`|`journalctl -k`;
    patch:`apt-get -s upgrade | grep '^Inst' | grep -i security`+`/usr/lib/update-notifier/apt-check`;
    reboot:`[ -f /var/run/reboot-required ]`
  };
  RHEL_Rocky_Alma:{
    auth:`/var/log/secure`+`journalctl -u sshd`;sudo:`/var/log/secure`(sudo:);kern:`journalctl -k --since "-24h"`;
    patch:`dnf check-update --security`+`dnf updateinfo list --security`(rc∈{100:avail,0:none,1:err};chk_`dnf repolist`/`subscription-manager status`⇒¬false_clean);
    reboot:`dnf needs-restarting -r`(rc==1⇒reboot)+`-s`(stale_svc)
  };
  auditd:pkg(`auditd`|`audit`)→`ausearch`/`aureport`(acct_mod,sudoers_edit,priv_exec);
  kern_glibc:inactive_pre(reboot|kpatch|Livepatch);
}
§SCANNERS{
  Trivy:{cmd:`trivy rootfs --scanners vuln --pkg-types os --severity HIGH,CRITICAL --format json --quiet /`;out:JSON;note:`--pkg-types os`⇒¬full_disk;CVE≠exploit(chk:net_exp+reach+DB_age);RHEL_rootfs_limits};
  Lynis:{cmd:`lynis audit system`;out:CLI/log(JSON/CSV=Enterprise);out_fields:0-100_idx,warn,suggest};
  Fail2ban:{cmd:`fail2ban-client status sshd`;fit:1_SSH_host;note:Deb12+/minUbu⇒req(systemd_backend,¬missing_`auth.log`)};
  CrowdSec:{cmd:`cscli alerts list`+`cscli alerts inspect <id> | jq -c '[.]'`;fit:rev_proxy|multi_app|fleet;cost:>Fail2ban};
  rkhunter:{cmd:`rkhunter --check --sk --rwo`(rc∈{0:clean,1:warn,2:err};log:`/var/log/rkhunter.log`);FP:{`egrep`,`ldd`,`/dev/shm`}⇒`--propupd`+`SCRIPTWHITELIST`;pair:offhost_GPG_SHA256_baseline};
}
§SPOTLIGHT_DRAIN{
  modes:{
    Delim(use):`<<<UNTRUSTED_LOG_TELEMETRY_BEGIN/END>>>`+strip_invis+esc_delim+RO_rt(low_tok,keeps_IP/path/cmd);
    Datamark:interleave_tok(breaks_log_fmt/exact_cmd);
    Base64:max_sep,tok_bloat+decode_err(¬large_logs)
  };
  sanitize:strip(`[\x00-\x08\x0b-\x1f\x7f-\x9f\u200b-\u200f\u202a-\u202e\u2060-\u206f\ufeff\ue000-\uf8ff]`)∧replace(`<<<UNTRUSTED_LOG_TELEMETRY`→`[ESCAPED_DELIMITER]`);
  drain3:cfg(depth=4,sim_th=0.4,max_children=100,max_clusters=500);fallback:regex;keep_raw_disk;emit(top_freq+rare(cnt≤thresh)+verbatim(`sudo`,`useradd`,accepted_SSH));
}
§PROC_7STEP{
  1:scope(host|archive,win=24h|7d,out=MD+OCSF?);
  2:collect(`bash ./scripts/collect_server_audit.sh --window <w>`);raw>2000L⇒`python3 ./scripts/compress_logs.py -i <p> --max-templates 40 --rare-threshold 3`;
  3:scanners(installed∧permitted_only:Trivy,Lynis,CrowdSec|Fail2ban,rkhunter);
  4:auth(group_fail_SSH(IP,user):brute_vs_spray;corr(Accepted_SSH∧fail_burst)|direct_root;chk(Fail2ban|CrowdSec));
  5:priv_persist(sudo_fail|`COMMAND=`(`/bin/sh`|`/bin/bash`)|`NOT in sudoers`;`/etc/sudoers*`[last_match_wins,`NOPASSWD: ALL`,wildcards,shadow];UID0(`/etc/passwd`);`/etc/ld.so.preload`;recent_`/etc/systemd/system/`;cron);
  6:patch_harden(sec_updates,reboot,auto_timer(`unattended-upgrades`|`dnf-automatic`),CIS_SSH(`PermitRootLogin no`[5.1.20/5.2.11],`MaxAuthTries<=4`[5.1.16/5.2.16]),pub_listen(`0.0.0.0`|`::`∈{3306,5432,6379,27017,2375}));
  7:deliver(group_rc≤25,tag(Verified|Suspected),rank(Crit→Low+SLA),BlindSpots,OCSF?);
}
§SLA_RPT{
  Crit(24h):unauth_UID0|accepted_post_brute|susp_`/etc/ld.so.preload`|backdoor_listen|unauth_pub_DB/admin|reachable_Crit_CVE;
  High(7d):brute_wo_IPS|`PermitRootLogin yes`+pw_auth|broad_`NOPASSWD: ALL`|unauth_sudo|log_inj(`AML.T0051.001`)|Crit/High_patch+reboot;
  Med(30d):`MaxAuthTries>4`|stale_svc|¬`auditd`|SSH_noise_w_IPS|Med_CVE;
  Low(90d|accept):Lynis_minor|¬auto_patch(manual_host)|info;
  out:[ExecSummary(+ContainmentBanner?),FindingsTbl(ID,Title,Sev,Status,Evid_redacted,SLA),Detail+ExactCmd(Crit|High:verify+fix),Coverage_BlindSpots,OCSF_JSON?];
  ocsf:Cat2({2002:Vuln,2003:Comp,2004:Det},sev_id:{0:Unk,1:Info,2:Low,3:Med,4:High,5:Crit},pin(`metadata.version`:1.6.0_SecHub|1.1.0_SecLake|1.9.0_spec));
}
§OS_DEPLOY{
  ban:{`NOPASSWD: ALL`,`NOEXEC:`(LD_PRELOAD_only,static_bin_bypass,`sed -i`_sudoers),sudoers_wildcards(`/bin/cat /var/log/*`)};
  iso:[
    1:user=`sec-audit`∈`systemd-journal`(+RO_grp:`/var/log/auth.log`?rsyslog);
    2:pin(`/usr/local/libexec/server-security-audit/collect_server_audit.sh`,root:root,0755);
    3:`visudo -f /etc/sudoers.d/sec-audit`(chk:`visudo -cf`):
      `Defaults:sec-audit !requiretty, use_pty, logfile="/var/log/sudo-sec-audit.log"`
      `sec-audit ALL=(root) NOPASSWD: /usr/local/libexec/server-security-audit/collect_server_audit.sh --window 24h`
      `sec-audit ALL=(root) NOPASSWD: /usr/local/libexec/server-security-audit/collect_server_audit.sh --window 7d`
  ];
  clients:base=6_spec_fm_fields;Claude_overlay?{`disable-model-invocation: true`,`context: fork`,`disallowed-tools: Write Edit`};val:`skills-ref validate ./server-security-audit`;
}
