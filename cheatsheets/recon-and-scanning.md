# Recon and Scanning Cheatsheet

Targets in examples are lab hosts. Replace with your scoped targets only.

## Passive recon

```bash
whois example.test
dig example.test A MX NS TXT +short
dig axfr example.test @ns1.example.test             # zone transfer test (own lab DNS)
subfinder -d example.test -silent -o subs.txt
curl -s 'https://crt.sh/?q=%25.example.test&output=json' | jq -r '.[].name_value' | sort -u
```

Also: search operators, Wayback Machine, public code repositories, JavaScript files, `robots.txt`, `sitemap.xml`, `security.txt`.

## Active recon and probing

```bash
httpx -l subs.txt -sc -title -td -o live.txt
ffuf -u https://target/FUZZ -w common.txt -mc 200,204,301,302,401,403 -o dirs.json
ffuf -u https://FUZZ.target/ -w subdomains.txt -mc 200,301,302 -H 'Host: FUZZ.target'
nuclei -l live.txt -severity medium,high,critical -rl 50 -o nuclei.txt
whatweb https://target
```

## Nmap

```bash
nmap -sn 10.10.10.0/24                              # host discovery
nmap -p- --min-rate 1000 -oA scans/all 10.10.10.5   # all TCP ports
nmap -sC -sV -p 22,80,445 -oA scans/detail 10.10.10.5
sudo nmap -sU --top-ports 50 10.10.10.5             # UDP
nmap --script vuln -p 445 10.10.10.5                # NSE vuln scripts (validate by hand)
```

| Flag | Meaning |
| --- | --- |
| `-sS` | SYN (half-open) scan, needs root |
| `-sT` | Full TCP connect scan |
| `-sU` | UDP scan |
| `-sV`, `-O`, `-sC` | Version, OS, default scripts |
| `-Pn` | Skip host discovery |
| `-T0` to `-T5` | Timing templates |
| `-oA` | Save all output formats |

Port states: **open** (listening), **closed** (reachable, nothing listening), **filtered** (blocked or no reply).

## Service enumeration

| Service | Commands |
| --- | --- |
| FTP 21 | `ftp target`, `nmap --script ftp-anon -p21 target` |
| SSH 22 | `ssh-audit target` |
| SMTP 25 | `nmap --script smtp-enum-users,smtp-open-relay -p25 target` |
| DNS 53 | `dig axfr @target domain` |
| SMB 445 | `smbclient -L //target -N`, `enum4linux-ng target`, `netexec smb target --shares -u '' -p ''` |
| SNMP 161/udp | `snmpwalk -v2c -c public target`, `onesixtyone target` |
| LDAP 389 | `ldapsearch -x -H ldap://target -s base namingcontexts` |
| MSSQL, MySQL | `nmap --script ms-sql-info,mysql-info -p1433,3306 target` |
| RDP 3389 | `nmap --script rdp-enum-encryption -p3389 target` |
| Redis 6379 | `redis-cli -h target info` |

## Organise results

```bash
mkdir -p scans/nmap && nmap -sC -sV -oA scans/nmap/target target
grep -h "open" scans/nmap/*.gnmap | head
```

Save raw output in `scans/`; reference it from the report instead of pasting.
