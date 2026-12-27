<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/signature-dark.svg">
  <img src="assets/signature-light.svg" width="100%" alt="Mohamed Reda — cybersecurity and information systems audit. Packet capture, SOC and IDS labs. Tétouan, Morocco.">
</picture>

# Quiet networks, loud alerts when it counts.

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

<br>

## 01 · NetScan

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/netscan-dark.svg">
  <img src="assets/netscan-light.svg" width="100%" alt="NetScan: two-layer Isolation Forest detection, per-packet and 5-second behavioral window, live calibrate-then-monitor mode, next to the Streamlit dashboard.">
</picture>

Two Isolation Forest layers watch live traffic: one scores every packet, the other scores each 5-second window of host behavior. Live mode calibrates for 120 seconds, then monitors and alerts only. I wrote the capture pipeline, the scoring layers and the dashboard.

[Code](https://github.com/Medreda-q/NetScan) · Python, PyShark, Scapy, scikit-learn, Streamlit

## 02 · Security labs

<table>
<tr>
<td width="50%" valign="top">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/soclab-dark.svg">
  <img src="assets/soclab-light.svg" width="100%" alt="Segmented SOC lab: pfSense firewall separating LAN, DMZ and Admin subnets, Suricata IDS inspection, Wazuh SIEM alerts.">
</picture>

**Segmented SOC lab** — *course work*

pfSense isolates LAN, DMZ and admin subnets. Suricata inspects traffic and Wazuh aggregates telemetry and alerts. Built the topology, wrote the firewall and IDS rules, and triaged test incidents.

</td>
<td width="50%" valign="top">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/snort-dark.svg">
  <img src="assets/snort-light.svg" width="100%" alt="Snort IDS/IPS lab: packet captured in Wireshark, matched against a custom Snort rule, then dropped and alerted.">
</picture>

**Snort IDS/IPS lab** — *course work*

Custom Snort signatures with Wireshark packet inspection, tracing the path from matched packet to alert and drop. Tuned rules to remove noise against controlled test traffic.

</td>
</tr>
</table>

## 03 · Stack

Kali Linux · Wireshark · Burp Suite · Snort · Suricata · pfSense · Wazuh · Cisco Packet Tracer · Python · Bash · C · MySQL · Docker · Git

## 04 · Certifications

| Year | Certification | Issuer |
| :-- | :-- | :-- |
| 2026 | Getting Started with Cisco Packet Tracer | Cisco |
| 2026 | NDG Linux Unhatched | Cisco |
| — | Introduction to Cybersecurity | Cisco |

## 05 · Languages

Arabic (native) · French (fluent) · English (professional)

<br>

<div align="center">

<sub>Tétouan, Morocco · built from source via <code>design/build.py</code></sub>

</div>
