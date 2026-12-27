<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/signature-dark.svg">
  <img src="assets/signature-light.svg" width="100%" alt="Mohamed Reda — Cybersecurity and Information Systems Audit, Tétouan, Morocco. Normal traffic baseline with one Signal Red Isolation Forest outlier spike.">
</picture>

</div>

# Find the anomaly before it becomes an incident.

DUT student in **Cybersecurity and Information Systems Audit** at EST Tétouan, Morocco. I build network detection tools and segmented security labs — from raw packet capture to triage.

**Open to a cybersecurity internship.**

<p>
  <a href="https://mohamedreda.is-a.dev/"><picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/btn-portfolio-dark.svg">
    <img src="assets/btn-portfolio-light.svg" height="36" alt="Portfolio">
  </picture></a>
  <a href="https://mohamedreda.is-a.dev/cv/"><picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/btn-cv-dark.svg">
    <img src="assets/btn-cv-light.svg" height="36" alt="CV">
  </picture></a>
  <a href="https://www.linkedin.com/in/mohamed-reda-qiyaoui/"><picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/btn-linkedin-dark.svg">
    <img src="assets/btn-linkedin-light.svg" height="36" alt="LinkedIn">
  </picture></a>
  <a href="https://profile.hackthebox.com/profile/019e4c42-7fcb-7013-ad01-d6f15f62bbfd"><picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/btn-hackthebox-dark.svg">
    <img src="assets/btn-hackthebox-light.svg" height="36" alt="HackTheBox">
  </picture></a>
  <a href="mailto:mohamedreda.labwork@gmail.com"><picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/btn-email-dark.svg">
    <img src="assets/btn-email-light.svg" height="36" alt="Email">
  </picture></a>
</p>

---

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/netscan-dark.svg">
  <img src="assets/netscan-light.svg" width="100%" alt="NetScan: two-layer Isolation Forest architecture (per-packet c=0.05, 5s behavioral window c=0.02, live calibrate-then-monitor alert-only) alongside the real Streamlit dashboard capture.">
</picture>

**NetScan** detects port scans, SYN floods, and unusual packet bursts without relying on static signatures. It combines two unsupervised **Isolation Forest** layers (per-packet forensic and 5-second behavioral windows across five source-IP features) with a live **calibrate-then-monitor** mode that learns baseline traffic before alerting and logging incidents to an audit trail. I designed and wrote it solo in Python.

**[Source code](https://github.com/Medreda-q/NetScan)** · Python · pyshark · Scapy · scikit-learn · Streamlit

---

### Security labs

<table>
<tr>
<td width="50%" valign="top">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/soclab-dark.svg">
  <img src="assets/soclab-light.svg" width="100%" alt="Segmented SOC lab: pfSense firewall separating LAN, DMZ, and ADMIN subnets monitored by Suricata IDS feeding alerts to Wazuh SIEM.">
</picture>

**Segmented SOC lab** — *course work*

pfSense isolates LAN, DMZ, and admin subnets, Suricata inspects traffic, and Wazuh aggregates telemetry and alerts. Built the topology, wrote firewall and IDS rules, and triaged test incidents.

</td>
<td width="50%" valign="top">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/snort-dark.svg">
  <img src="assets/snort-light.svg" width="100%" alt="Snort IDS/IPS lab: packet captured in Wireshark, matched against custom Snort rule, then dropped and alerted.">
</picture>

**Snort IDS/IPS lab** — *course work*

Custom Snort signatures paired with Wireshark packet inspection, tracing the full path from matched packet to alert and drop. Tuned rules to eliminate noise against controlled test traffic.

</td>
</tr>
</table>

---

### Stack

Kali Linux · Wireshark · Burp Suite · Snort · Suricata · pfSense · Wazuh · Cisco Packet Tracer · Python · Bash · C · MySQL · Docker · Git

### Certifications

| Year | Certification | Issuer |
| :-- | :-- | :-- |
| 2026 | Getting Started with Cisco Packet Tracer | Cisco |
| 2026 | NDG Linux Unhatched | Cisco |
| — | Introduction to Cybersecurity | Cisco |

### Languages

Arabic (native) · French (fluent) · English (professional)

---

<div align="center">

<sub>Tétouan, Morocco · built from source via <code>design/build.py</code></sub>

</div>
