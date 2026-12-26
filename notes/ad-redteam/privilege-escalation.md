# Privilege Escalation Checklists

Vertical escalation gives higher rights; horizontal reaches a peer's access. Enumerate first, exploit second. Automate with LinPEAS and WinPEAS, then verify by hand.

## Linux

| Check | Command | Look for |
| --- | --- | --- |
| Identity | `id; sudo -l` | Sudo rules with NOPASSWD, wildcard or editor/shell escapes (GTFOBins) |
| SUID/SGID | `find / -perm -4000 -type f 2>/dev/null` | Unusual SUID binaries |
| Capabilities | `getcap -r / 2>/dev/null` | `cap_setuid`, `cap_dac_override` |
| Cron | `cat /etc/crontab; ls -la /etc/cron*` | Root jobs running writable scripts |
| Writable files | `find / -writable -type f 2>/dev/null \| grep -v proc` | Writable service files, scripts, `/etc/passwd` |
| PATH hijack | `echo $PATH` | Writable directories early in PATH for root scripts |
| Services | `ss -tulpn`, `ps aux` | Internal-only services, root processes |
| Credentials | `grep -rniE 'password\|secret' /var/www /opt /home 2>/dev/null` | Config files, history, keys |
| Groups | `id` | `docker`, `lxd`, `disk`, `adm` group privileges |
| Kernel | `uname -a` | Old kernel with a local exploit (last resort) |
| NFS | `cat /etc/exports` | `no_root_squash` |

## Windows

| Check | Command | Look for |
| --- | --- | --- |
| Identity | `whoami /all` | `SeImpersonatePrivilege`, `SeBackupPrivilege`, `SeDebugPrivilege` |
| System | `systeminfo` | Missing patches |
| Services | `sc qc <svc>`, `wmic service get name,pathname,startmode` | Unquoted service paths, weak service permissions |
| Permissions | `icacls "C:\path"`, `accesschk.exe` | Writable service binaries and folders |
| Scheduled tasks | `schtasks /query /fo LIST /v` | Tasks as SYSTEM running writable files |
| AlwaysInstallElevated | `reg query HKLM\SOFTWARE\Policies\Microsoft\Windows\Installer` | Both HKLM and HKCU set to 1 |
| Stored credentials | `cmdkey /list`, unattend files, registry autologon | Reusable creds |
| Token abuse | Potato-family techniques with `SeImpersonate` | Service account to SYSTEM |
| DLL hijacking | Process Monitor | Writable search path for a privileged process |
| UAC | `whoami /groups` | Medium integrity admin needing bypass |

## Reference sites

GTFOBins (Linux binaries), LOLBAS (Windows living-off-the-land), HackTricks, PayloadsAllTheThings.

## Report phrasing

State the starting privilege, the exact misconfiguration, the command that proves the escalation, and the fix (remove SUID, fix service ACL, quote the path, remove excess sudo rights, drop the privilege).

## Lab evidence

- [ ] Host: ______ | Finding IDs: ______ | Evidence: `evidence/network/`
