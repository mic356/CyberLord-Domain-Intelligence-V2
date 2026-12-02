"""Grounded, code-maintained Dashboard AI guidance for CyberLord."""

FEATURES = {
    "dashboard": "Dashboard: your signed-in home. It shows the main AI chat, plan options, account-aware tools, and links to every workspace.",
    "domain": "Domain Security Scan: enter a domain you own or are authorised to assess. It reviews public DNS, TLS, HTTP security headers and cookie posture; then read the evidence, limitations and remediation in the result.",
    "subdomain": "Subdomain Intelligence: checks common hostnames beneath a domain and reports public DNS observations. It is an inventory aid, not proof that a host is vulnerable.",
    "email security": "Email Security: reviews MX, SPF, DMARC and selected DKIM record posture for a domain. It cannot prove mailbox ownership or successful delivery.",
    "dns": "DNS Intelligence: looks up selected public DNS record types such as A, AAAA, MX, NS, TXT, CAA, PTR and SOA.",
    "technology": "Technology Fingerprint: reports visible technology hints from a public website. Treat the output as an indicator and verify it before acting.",
    "ip": "IP Intelligence: reviews public IP and registration context. It does not locate people or expose private-network details.",
    "phone": "Phone Intelligence: reports number-format, region, carrier and timezone hints only; it does not track a person's live location.",
    "email review": "Individual Email Review: checks an email address's syntax and its domain's mail posture. It does not prove that a mailbox exists or belongs to a person.",
    "breach": "Breach Exposure: checks exposure through the configured provider. Results depend on that provider and should be handled as sensitive indicators.",
    "attack surface": "Attack Surface Map: combines the available inventory checks into one evidence-led overview.",
    "cve": "CVE Intelligence: gives evidence-led vulnerability context. Confirm the product, version, configuration and vendor guidance before treating a CVE as applicable.",
    "compare": "Compare Domains: runs comparable public checks against two domains and highlights the differences.",
    "port": "Limited Port Scanner: requires an available configured Kali worker and explicit authorisation. Use it only for systems you own or are authorised to assess.",
    "deep scan": "Deep Scan: runs the available public-domain checks together and presents a consolidated report. It is not proof of compromise.",
    "academy": "CyberLord Academy: structured cybersecurity courses, lessons, quizzes and progress tracking. Open a course, complete lessons, then use the Tutor for lesson-aware help.",
    "tutor": "Academy Tutor: cybersecurity-only, lesson-aware chat with optional image analysis, voice features and an attached-image workflow. Free accounts have a daily question allowance; Tutor Pro removes that limit.",
    "monitoring": "Domain Monitoring: available on eligible paid plans. Add a domain, publish the exact TXT token at _cyberlord-verification.<domain>, click Verify ownership, then CyberLord schedules passive checks and records alerts. It never changes DNS for you.",
    "billing": "Plans and billing: choose Free, Pro, Pro Plus or the Tutor Pro add-on in the dashboard. Paystack is the supported checkout provider; access is activated only after server-side payment verification succeeds.",
    "payment": "Plans and billing: choose Free, Pro, Pro Plus or the Tutor Pro add-on in the dashboard. Paystack is the supported checkout provider; access is activated only after server-side payment verification succeeds.",
    "super mode": "Super Mode: one workspace for research, documents, YouTube, voice notes and private knowledge notes. It shares the central AI and account memory with Dashboard AI, Tutor and linked messaging accounts.",
    "messaging": "Messaging accounts: link WhatsApp or Telegram from account settings with a one-time code. Linked chats can use the shared AI and private account memory.",
    "interaction board": "Interaction Board: the community discussion area where signed-in users can create posts, attach supported images, reply and manage their own content.",
    "security centre": "Security Centre: the account-facing hub for CyberLord's security resources and controls.",
}

OVERVIEW = "CyberLord navigation and workflows: Dashboard AI and security tools; Academy and the cybersecurity Tutor; Domain Monitoring; plans and Paystack billing; Super Mode; linked WhatsApp/Telegram messaging; Interaction Board; and Security Centre. Ask me about any named area and I will explain only what this site implements. For every scan, confirm authorisation, submit the target, then review evidence, limitations and remediation."


def answer_site_feature_question(question):
    text = str(question or "").lower().strip()
    if not text:
        return None
    broad_terms = ("website", "site", "navigation", "feature", "features", "what can cyberlord", "how does cyberlord", "get started", "workflows")
    matches = [description for key, description in FEATURES.items() if key in text]
    if matches:
        return "\n\n".join(dict.fromkeys(matches))
    if any(term in text for term in broad_terms):
        return OVERVIEW
    return None
