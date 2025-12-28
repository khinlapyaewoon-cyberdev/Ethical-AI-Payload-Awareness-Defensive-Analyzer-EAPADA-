#!/usr/bin/env python3
# AI Payload Awareness & Defensive Analyzer (Ethical)

import os
import re
import math
import streamlit as st
import matplotlib.pyplot as plt
from huggingface_hub import InferenceClient

# ==================================================
# 🔐 PROXY CLEAR
# ==================================================
for k in ["HTTP_PROXY", "HTTPS_PROXY", "ALL_PROXY"]:
    os.environ[k] = ""

# ==================================================
# 🔐 HF CONFIG
# ==================================================
HF_TOKEN_EMBEDDED = "HF_TOKEN"
LLaMA_MODEL = "meta-llama/Llama-3.1-8B-Instruct"

client = InferenceClient(
    model=LLaMA_MODEL,
    token=HF_TOKEN_EMBEDDED,
    timeout=120
)

# ==================================================
# 🧠 PAYLOAD CLASSES (EXPANDED – SAFE)
# ==================================================
PAYLOAD_CLASSES = {

    # =========================
    # 🧪 CLIENT-SIDE / UI
    # =========================
    "Client-Side Injection": [
        "<script", "onerror=", "onload=", "onclick=",
        "javascript:", "data:text/html",
        "document.cookie", "window.location"
    ],

    "DOM Manipulation Abuse": [
        "innerHTML", "outerHTML", "document.write",
        "location.hash", "eval("
    ],

    "Clickjacking / UI Redress": [
        "iframe", "frameborder", "allowfullscreen"
    ],

    # =========================
    # 🗄️ SERVER-SIDE INJECTION
    # =========================
    "SQL Injection": [
        "' or ", "\" or ", "union select",
        "select from", "1=1", "sleep(", "benchmark("
    ],

    "NoSQL Injection": [
        "$ne", "$gt", "$where", "mapReduce"
    ],

    "Command Injection": [
        "; ", "&&", "||", "|", "`", "$(",
        "cmd.exe", "/bin/sh"
    ],

    "SSTI": [
        "{{", "}}", "${", "#{", "<#"
    ],

    # =========================
    # 📁 FILE / PATH
    # =========================
    "Path Traversal": [
        "../", "..\\", "%2e%2e", "%252e%252e"
    ],

    "File Inclusion": [
        "file=", "page=", "include="
    ],

    "File Upload Abuse": [
        "filename=", "content-type:",
        ".php", ".jsp", ".exe", ".sh"
    ],

    # =========================
    # 🔐 AUTH / SESSION
    # =========================
    "Auth Bypass": [
        "role=", "admin=true", "isAdmin",
        "access_level"
    ],

    "Session Abuse": [
        "sessionid", "phpsessid",
        "jsessionid", "token="
    ],

    "JWT Abuse": [
        "eyJ", "alg=none", "jwt"
    ],

    # =========================
    # 🔑 AUTHZ / LOGIC
    # =========================
    "Authorization Abuse (IDOR)": [
        "user_id=", "account_id=",
        "order_id=", "object_id="
    ],

    "Business Logic Abuse": [
        "step=", "state=", "workflow=",
        "process="
    ],

    "Race Condition Indicators": [
        "retry", "resend", "confirm"
    ],

    # =========================
    # 🌐 REQUEST / PROTOCOL
    # =========================
    "Header Injection": [
        "\\r\\n", "%0d%0a", "Set-Cookie:"
    ],

    "Request Smuggling": [
        "transfer-encoding", "content-length"
    ],

    "CORS Misconfiguration": [
        "access-control-allow-origin",
        "credentials=true"
    ],

    "Open Redirect": [
        "redirect=", "url=", "next=", "return="
    ],

    "Cache Poisoning": [
        "host:", "x-forwarded-host"
    ],

    # =========================
    # 🛰️ RECON / ENUMERATION
    # =========================
    "Parameter Discovery": [
        "debug", "test", "config", "backup"
    ],

    "Endpoint Enumeration": [
        "/api/", "/admin", "/internal"
    ],

    "Technology Fingerprinting": [
        "phpinfo", "server:", "x-powered-by"
    ],

    # =========================
    # 🧠 SERIALIZATION / MEMORY
    # =========================
    "Unsafe Deserialization": [
        "rO0AB", "java.io.Serializable",
        "pickle", "__reduce__"
    ],

    # =========================
    # 📉 DOS / RESOURCE
    # =========================
    "Resource Exhaustion": [
        "AAAA", "regex", "recursive", "repeat"
    ],

    "Application-Level DoS": [
        "timeout", "delay", "sleep"
    ],

    # =========================
    # 🔐 CRYPTO / CONFIG
    # =========================
    "Cryptographic Misuse": [
        "md5", "sha1", "des", "base64"
    ],

    "Sensitive Data Exposure": [
        "apikey", "secret", "password",
        "private_key"
    ],

    "Insecure Configuration": [
        "debug=true", "dev=true", "test=true"
    ]
}


# ==================================================
# 🧠 MITRE + OWASP
# ==================================================
MITRE_MAP = {
    "Client-Side Injection": ["TA0001", "T1059", "T1203"],
    "SQL Injection": ["TA0001", "T1190", "TA0006"],
    "Command Injection": ["TA0002", "T1059", "TA0004"],
    "Path Traversal": ["TA0001", "T1006", "TA0006"],
    "File Upload Abuse": ["TA0002", "TA0003", "T1505"],
    "SSTI": ["TA0002", "T1059"],
    "Auth Bypass": ["TA0001", "T1078"],
    "Session Abuse": ["TA0006", "T1539"],
    "IDOR": ["TA0001", "TA0005"],
    "Open Redirect": ["TA0043", "TA0006"],
    "Business Logic Abuse": ["TA0005", "TA0040"],
    "Header Injection": ["TA0005", "TA0040"],
    "CORS Misconfig": ["TA0006", "TA0008"],
    "Cache Poisoning": ["TA0005", "TA0040"],
    "Recon": ["TA0043", "T1596"],
    "Enumeration": ["TA0043", "T1110"],
    "Unsafe Deserialization": ["TA0002", "TA0004"],
    "Resource Exhaustion": ["TA0040", "T1499"],
    "Crypto Failures": ["TA0006", "T1552"],
    "DOM Manipulation Abuse": ["TA0001", "T1203"],
    "Clickjacking / UI Redress": ["TA0001", "T1189"],
    "NoSQL Injection": ["TA0001", "T1190"],
    "JWT Abuse": ["TA0006", "T1552"],
    "Authorization Abuse (IDOR)": ["TA0001", "TA0005"],
    "Race Condition Indicators": ["TA0005", "TA0040"],
    "Request Smuggling": ["TA0005", "TA0040"],
    "Parameter Discovery": ["TA0043", "T1596"],
    "Endpoint Enumeration": ["TA0043", "T1595"],
    "Technology Fingerprinting": ["TA0043", "T1592"],
    "Application-Level DoS": ["TA0040", "T1499"],
    "Sensitive Data Exposure": ["TA0006", "T1552"],
    "Insecure Configuration": ["TA0005", "TA0040"]
}


OWASP_MAP = {
    "Client-Side Injection": "A03: Injection",
    "SQL Injection": "A03: Injection",
    "Command Injection": "A03: Injection",
    "Path Traversal": "A01: Broken Access Control",
    "File Upload Abuse": "A08: Software and Data Integrity Failures",
    "SSTI": "A03: Injection",
    "Auth Bypass": "A07: Identification & Authentication Failures",
    "Session Abuse": "A07: Identification & Authentication Failures",
    "IDOR": "A01: Broken Access Control",
    "Open Redirect": "A01: Broken Access Control",
    "Business Logic Abuse": "A04: Insecure Design",
    "Header Injection": "A05: Security Misconfiguration",
    "CORS Misconfig": "A05: Security Misconfiguration",
    "Cache Poisoning": "A05: Security Misconfiguration",
    "Recon": "A05: Security Misconfiguration",
    "Enumeration": "A07: Identification & Authentication Failures",
    "Unsafe Deserialization": "A08: Software and Data Integrity Failures",
    "Resource Exhaustion": "A04: Insecure Design",
    "Crypto Failures": "A02: Cryptographic Failures",
    "DOM Manipulation Abuse": "A03: Injection",
    "Clickjacking / UI Redress": "A05: Security Misconfiguration",
    "NoSQL Injection": "A03: Injection",
    "JWT Abuse": "A02: Cryptographic Failures",
    "Authorization Abuse (IDOR)": "A01: Broken Access Control",
    "Race Condition Indicators": "A04: Insecure Design",
    "Request Smuggling": "A05: Security Misconfiguration",
    "Parameter Discovery": "A05: Security Misconfiguration",
    "Endpoint Enumeration": "A05: Security Misconfiguration",
    "Technology Fingerprinting": "A05: Security Misconfiguration",
    "Application-Level DoS": "A04: Insecure Design",
    "Sensitive Data Exposure": "A02: Cryptographic Failures",
    "Insecure Configuration": "A05: Security Misconfiguration"
}

# ==================================================
# 🔍 PAYLOAD CLASS DETECTION
# ==================================================
def detect_payload_classes(text):
    findings = {}
    for cls, patterns in PAYLOAD_CLASSES.items():
        for p in patterns:
            if p.lower() in text.lower():
                findings.setdefault(cls, []).append(p)
    return findings

# ==================================================
# 📊 RISK SCORING (DEFENSIVE)
# ==================================================
def calculate_risk(payload_findings):
    score = 0
    for cls in payload_findings:
        score += 2
    return min(score, 10)

def risk_level(score):
    if score >= 7:
        return "HIGH"
    elif score >= 4:
        return "MEDIUM"
    return "LOW"

# ==================================================
# 🤖 LLaMA DEFENSIVE PROMPT
# ==================================================
def llama_defensive_analysis(vuln, payloads, temperature):
    mitre = MITRE_MAP.get(vuln, ["Not mapped"])
    owasp = OWASP_MAP.get(vuln, "Not mapped")

    prompt = f"""
You are a defensive cybersecurity analyst.

Vulnerability:
{vuln}

Detected Payload Indicators:
{payloads}

MITRE ATT&CK Mapping:
{mitre}

OWASP Mapping:
{owasp}

Explain:
1. Relevant attack categories (high-level)
2. Why attackers attempt these payload classes
3. Why this vulnerability is risky
4. How to prevent and harden against it
5. Secure configuration steps
6. Monitoring and detection advice

Do NOT provide exploit payloads or attack steps.
"""

    response = client.chat.completions.create(
        messages=[
            {"role": "system", "content": "You are a defensive cybersecurity analyst."},
            {"role": "user", "content": prompt}
        ],
        temperature=temperature,
        max_tokens=900
    )
    return response.choices[0].message.content


# ==================================================
# 📄 STRUCTURED TXT REPORT
# ==================================================
def build_report(payload_findings, analysis_results, risk):
    report = []
    report.append("AI DEFENSIVE PAYLOAD AWARENESS REPORT")
    report.append("=" * 55)
    report.append(f"Overall Risk Level: {risk_level(risk)}")
    report.append("")

    for vuln, content in analysis_results.items():
        report.append(f"[VULNERABILITY] {vuln}")
        report.append("-" * 55)
        report.append(content)
        report.append("")

    return "\n".join(report)

# ==================================================
# 📊 DASHBOARD
# ==================================================
def plot_payload_chart(payload_findings):
    labels = list(payload_findings.keys())
    values = [len(v) for v in payload_findings.values()]

    if not labels:
        return

    plt.figure()
    plt.bar(labels, values)
    plt.xticks(rotation=45, ha="right")
    plt.title("Detected Payload Classes")
    plt.tight_layout()
    st.pyplot(plt)

# ==================================================
# 🖥️ STREAMLIT UI
# ==================================================
st.set_page_config(page_title="AI Payload Awareness (Defensive)", layout="wide")

st.title("🛡️ AI Payload Awareness & Defensive Analyzer")

st.sidebar.header("Configuration")
temperature = st.sidebar.slider("LLaMA Temperature", 0.0, 1.0, 0.2, 0.05)

uploaded = st.file_uploader("Upload Recon / Log TXT", type=["txt"])

if uploaded:
    text = uploaded.read().decode("utf-8")

    if st.button("Run Defensive Analysis"):
        with st.spinner("Analyzing with NLP + LLaMA..."):
            payload_findings = detect_payload_classes(text)
            risk = calculate_risk(payload_findings)

            analysis_results = {}
            for vuln in payload_findings.keys():
                analysis_results[vuln] = llama_defensive_analysis(
                    vuln,
                    payload_findings[vuln],
                    temperature
                )

            report_txt = build_report(payload_findings, analysis_results, risk)

        st.success("Analysis Complete")

        # ===== DASHBOARD =====
        st.subheader("📊 Visual Dashboard")
        plot_payload_chart(payload_findings)

        st.metric("Overall Risk Score", risk)
        st.metric("Risk Level", risk_level(risk))

        # ===== REPORT =====
        st.subheader("📄 Structured Defensive Report")
        st.text_area("Report Output", report_txt, height=500)

        st.download_button(
            "Download Report (.txt)",
            report_txt,
            file_name="defensive_payload_awareness_report.txt"
        )
