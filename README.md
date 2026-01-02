# 🛡️ AI Payload Awareness & Defensive Analyzer (EAPADA)
***Tool Completion Date*** December 2025

**AI-Driven Payload Awareness & Defensive Analysis Streamlit App**

AI Payload Awareness & Defensive Analyzer is a **strictly defensive cybersecurity analysis tool** designed to analyze reconnaissance, logs, and scan `.txt` files to **identify payload indicators, map them to attack categories, and provide prevention-focused guidance** — **without generating exploits, payloads, or offensive instructions**.

> ⚠️ **Warning:** Use only on systems you own or are explicitly authorized to analyze.

---

## 🧠 Features

- **Expanded Payload Awareness Detection**
  - Client-side injection indicators
  - Server-side injection indicators
  - Authentication & session abuse patterns
  - Authorization abuse (IDOR)
  - File, path, and upload abuse indicators
  - Business logic and race condition indicators
  - Protocol, header, and CORS misconfiguration indicators
  - Recon, enumeration, and fingerprinting indicators
  - Cryptographic misuse and sensitive data exposure

- **Defensive Risk Scoring**
  - Automatic risk score calculation
  - Risk classification: **LOW / MEDIUM / HIGH**
  - Defensive-only scoring logic

- **MITRE ATT&CK Mapping**
  - High-level tactic and technique mapping
  - Defensive interpretation only

- **OWASP Top 10 Mapping**
  - Clear alignment with OWASP risk categories
  - Helps prioritize remediation

- **LLaMA 3.1 Defensive AI Analysis**
  - Explains attacker intent at a high level
  - Highlights why detected payload classes are risky
  - Provides prevention and hardening guidance
  - Includes monitoring and detection advice
  - **No exploit payloads or attack steps**

- **Visual Dashboard**
  - Payload class distribution chart
  - Risk metrics and indicators

- **Structured Defensive Report**
  - Human-readable TXT report
  - Evidence-driven explanations
  - Ready for SOC, Blue Team, or academic review

---

## ⚙️ Installation

pip install streamlit matplotlib huggingface_hub

---

## ▶️ Usage

streamlit run app.py

Upload a recon or log `.txt` file  
Adjust LLaMA temperature (analysis depth)  
Click **Run Defensive Analysis**  
Review dashboard, risk metrics, and report  
Download the structured defensive report  

---

## 🔍 Detection Categories

Client-Side Injection  
DOM Manipulation Abuse  
Clickjacking / UI Redress  

SQL Injection  
NoSQL Injection  
Command Injection  
Server-Side Template Injection (SSTI)  

Path Traversal  
File Inclusion  
File Upload Abuse  

Authentication Bypass  
Session Abuse  
JWT Abuse  

Authorization Abuse (IDOR)  
Business Logic Abuse  
Race Condition Indicators  

Header Injection  
Request Smuggling  
CORS Misconfiguration  
Open Redirect  
Cache Poisoning  

Parameter Discovery  
Endpoint Enumeration  
Technology Fingerprinting  

Unsafe Deserialization  
Resource Exhaustion  
Application-Level DoS  

Cryptographic Misuse  
Sensitive Data Exposure  
Insecure Configuration  

---

## 🧩 How It Works

Recon / Log TXT File  
↓  
Payload Pattern Detection (Regex & Heuristics)  
↓  
Payload Class Classification  
↓  
Risk Scoring (Defensive)  
↓  
MITRE ATT&CK & OWASP Mapping  
↓  
LLaMA 3.1 Defensive Reasoning  
↓  
Visual Dashboard & TXT Report Export  

---

## 👤 Author

Khin La Pyae Woon  
AI-Enhanced Ethical Hacking | Cyber Defense | Digital Forensics | Analyze | Developing 

Portfolio: https://khinlapyaewoon-cyberdev.vercel.app  
LinkedIn: www.linkedin.com/in/khin-la-pyae-woon-ba59183a2  
WhatsApp: https://wa.me/qr/MJYX74CQ5VA4D1  

---

## 📜 License & Ethics

This tool is released **strictly for educational, defensive, and research purposes only**.

🚫 **Prohibited Uses**
- Exploit development
- Payload crafting
- Offensive security operations
- Unauthorized analysis

This tool is designed to **raise payload awareness, strengthen defenses, and support secure system design — never to attack**.
