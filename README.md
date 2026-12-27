<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/signature-dark.svg">
  <img src="assets/signature-light.svg" width="100%" alt="Mohamed Reda — Cybersecurity, information systems audit. Capture, detect, verdict, respond.">
</picture>

</div>

# I break networks, then I defend them.

I am a DUT student in **Cybersecurity and Information Systems Audit** at EST Tétouan, Morocco. I build small security labs: an intrusion detection system that learns traffic instead of trusting signatures, and a segmented network with a SIEM watching it.

**Open to a cybersecurity internship.**

<p>
  <a href="https://mohamedreda.is-a.dev"><picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/btn-portfolio-dark.svg">
    <img src="assets/btn-portfolio-light.svg" height="38" alt="Portfolio">
  </picture></a>
  <a href="https://mohamedreda.is-a.dev/cv/"><picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/btn-cv-dark.svg">
    <img src="assets/btn-cv-light.svg" height="38" alt="CV">
  </picture></a>
  <a href="https://linkedin.com/in/mohamed-reda-qiyaoui"><picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/btn-linkedin-dark.svg">
    <img src="assets/btn-linkedin-light.svg" height="38" alt="LinkedIn">
  </picture></a>
  <a href="https://profile.hackthebox.com/profile/019e4c42-7fcb-7013-ad01-d6f15f62bbfd"><picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/btn-hackthebox-dark.svg">
    <img src="assets/btn-hackthebox-light.svg" height="38" alt="HackTheBox">
  </picture></a>
  <a href="mailto:mohamedreda.labwork@gmail.com"><picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/btn-email-dark.svg">
    <img src="assets/btn-email-light.svg" height="38" alt="Email">
  </picture></a>
</p>

---

### NetScan

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/netscan-dark.svg">
  <img src="assets/netscan-light.svg" width="100%" alt="NetScan: raw packets, then features, then an unsupervised model. A flat traffic chart spikes at one point and is marked ANOMALY.">
</picture>

A network intrusion detection system that spots SYN scans and SYN flood attacks in real time, without a list of known signatures. It captures packets, turns each session into features, and lets an unsupervised model decide what looks wrong. I wrote it on my own, in Python with Scapy and scikit-learn.

**[Code](https://github.com/Medreda-q/NetScan)** · Python · Scapy · scikit-learn

---

### Two more labs

<table>
<tr>
<td width="50%" valign="top">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/soclab-dark.svg">
  <img src="assets/soclab-light.svg" width="100%" alt="Segmented SOC: a pfSense firewall in front of LAN, DMZ and admin lanes, with alerts going to a SIEM.">
</picture>

**Segmented SOC lab** — *course work*

pfSense splits the network into segments, Suricata watches the traffic, and Wazuh collects the telemetry and the alerts. I built the topology, wrote the firewall and IDS rules, and read the incidents.

</td>
<td width="50%" valign="top">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/snort-dark.svg">
  <img src="assets/snort-light.svg" width="100%" alt="Rule to alert: a Snort rule inspects a packet, matches, then drops it and raises an alert.">
</picture>

**Snort IDS/IPS lab** — *course work*

A lab on detection: custom Snort rules, packet inspection in Wireshark, and the alert path from a matched signature to a blocked packet. I tuned the rules until the traffic I sent was the only traffic that fired.

</td>
</tr>
</table>

---

### Tools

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

<sub>Tétouan, Morocco · every image on this page is drawn in this repo from <code>design/build.py</code></sub>

</div>
