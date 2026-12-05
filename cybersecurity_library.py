"""Original, practical cybersecurity guides for the CyberLord library."""

GUIDES = [
    {
        "id": "security-foundations",
        "title": "Cybersecurity Foundations",
        "category": "Foundations",
        "level": "Beginner",
        "description": "Build a clear mental model for protecting accounts, devices, data, and services.",
        "plan": 0,
        "sections": [
            ("Start with assets and risk", "List the information and services that matter, who depends on them, and what could happen if they are exposed, changed, or unavailable. Prioritize controls by likely impact rather than by fear."),
            ("Use layered safeguards", "Use unique passwords stored in a password manager, enable multifactor authentication, keep software current, encrypt portable devices, and maintain backups that you can restore."),
            ("Notice and report incidents", "Record what happened, when it began, and which accounts or devices may be affected. Use a trusted device to change credentials, revoke active sessions, and contact the relevant provider or response team."),
        ],
        "checklist": ["Turn on multifactor authentication for primary email.", "Confirm automatic updates are enabled.", "Test that an important backup can be restored."],
    },
    {
        "id": "account-and-identity-security",
        "title": "Account and Identity Security",
        "category": "Identity",
        "level": "Beginner",
        "description": "Protect sign-in credentials, recovery methods, and online identity from common attacks.",
        "plan": 0,
        "sections": [
            ("Make credentials resilient", "Use a different long, randomly generated password for every service. A reputable password manager makes unique credentials practical and helps identify reused or exposed passwords."),
            ("Strengthen account recovery", "Protect the email account used for password resets, review recovery addresses and phone numbers, and store recovery codes somewhere separate from the device they protect."),
            ("Review sign-in activity", "Use each service's security page to review recent sessions, connected applications, and devices. End sessions you do not recognize and remove integrations you no longer use."),
        ],
        "checklist": ["Replace reused passwords on important accounts.", "Enable a phishing-resistant sign-in option where available.", "Review recovery details and saved sessions."],
    },
    {
        "id": "network-security-basics",
        "title": "Network Security Basics",
        "category": "Networks",
        "level": "Beginner",
        "description": "Understand home and small-office networks and apply sensible defensive settings.",
        "plan": 0,
        "sections": [
            ("Know the network boundary", "A router connects local devices to other networks and often provides Wi-Fi, address assignment, and firewall functions. Keep its administration separate from everyday browsing accounts."),
            ("Harden wireless access", "Use current router firmware and WPA2-AES or WPA3 security, set a unique Wi-Fi passphrase, disable unused remote administration, and use a guest network for visitors and less-trusted devices."),
            ("Segment and observe", "Separate devices with different trust levels when the router supports it. Keep a simple inventory and investigate unexpected devices or configuration changes through the router's official interface."),
        ],
        "checklist": ["Change default router administrator credentials.", "Install current firmware from the manufacturer.", "Disable features and services that are not needed."],
    },
    {
        "id": "web-application-security",
        "title": "Web Application Security Essentials",
        "category": "Application Security",
        "level": "Intermediate",
        "description": "Learn the defensive habits that reduce common web application weaknesses.",
        "plan": 1,
        "sections": [
            ("Validate every boundary", "Treat browser input, uploaded files, headers, and third-party responses as untrusted. Validate data on the server with explicit rules and use context-aware output encoding."),
            ("Protect identity and access", "Use established authentication libraries, secure session cookies, CSRF protections for state-changing browser requests, and authorization checks on every sensitive operation."),
            ("Reduce deployment exposure", "Keep dependencies current, store secrets outside source control, disable debug output in production, set protective HTTP headers, and log security-relevant events without recording passwords or tokens."),
        ],
        "checklist": ["Check access control on every sensitive route.", "Verify session and CSRF settings in production.", "Review dependency and secret-handling practices."],
    },
    {
        "id": "incident-response-primer",
        "title": "Incident Response Primer",
        "category": "Incident Response",
        "level": "Intermediate",
        "description": "Prepare a calm, evidence-aware response to suspected account or system compromise.",
        "plan": 1,
        "sections": [
            ("Prepare before an incident", "Define who can make decisions, how to contact service providers, where backups and recovery instructions are stored, and how to preserve relevant records."),
            ("Contain carefully", "Prioritize safety and business continuity. Isolate affected systems when appropriate, revoke compromised sessions and credentials, and avoid wiping or rebuilding devices before useful evidence is preserved."),
            ("Recover and learn", "Restore from known-good sources, patch the underlying weakness, monitor for recurrence, and document the timeline, decisions, impact, and improvements."),
        ],
        "checklist": ["Write down incident contacts and escalation paths.", "Know how to revoke sessions and rotate credentials.", "Record a restoration procedure and verify backups."],
    },
    {
        "id": "digital-forensics-fundamentals",
        "title": "Digital Forensics Fundamentals",
        "category": "Forensics",
        "level": "Advanced",
        "description": "Learn the principles of preserving digital evidence and documenting findings responsibly.",
        "plan": 2,
        "sections": [
            ("Preserve before analysis", "Keep the original evidence unchanged whenever possible. Record the source, date, time zone, collector, tools, and each transfer or handling action."),
            ("Verify integrity", "Use documented cryptographic hashes to compare evidence copies. Work from a verified copy and retain the original according to the applicable policy and legal requirements."),
            ("Report observations clearly", "Separate observed facts from interpretation, state limitations, identify the method and tool versions used, and explain how another qualified reviewer could reproduce the work."),
        ],
        "checklist": ["Document authorization and scope before collection.", "Record timestamps with their time zone and source.", "Preserve originals and verify working-copy integrity."],
    },
    {
        "id": "cryptography-in-practice",
        "title": "Cryptography in Practice",
        "category": "Cryptography",
        "level": "Advanced",
        "description": "Choose and operate cryptographic protections using established libraries and sound key practices.",
        "plan": 2,
        "sections": [
            ("Use cryptography for a defined purpose", "Encryption protects confidentiality, signatures support authenticity and integrity, and hashes identify data. Select a reviewed protocol and library designed for the use case instead of designing a new primitive."),
            ("Protect keys throughout their life", "Generate keys with secure randomness, restrict access, keep secrets out of logs and source control, rotate or revoke keys through a documented process, and maintain recovery plans."),
            ("Verify secure configuration", "Use current protocol defaults, validate certificate chains and names, avoid deprecated algorithms, and test error paths so that failed verification does not silently permit access."),
        ],
        "checklist": ["Use maintained cryptographic libraries and protocols.", "Limit key access and document rotation procedures.", "Verify certificates and fail safely on validation errors."],
    },
]

GUIDE_BY_ID = {guide["id"]: guide for guide in GUIDES}

REFERENCES = [
    ("NIST Cybersecurity Framework", "https://www.nist.gov/cyberframework"),
    ("CISA Secure Our World", "https://www.cisa.gov/secure-our-world"),
    ("OWASP Cheat Sheet Series", "https://cheatsheetseries.owasp.org/"),
    ("OWASP Top 10", "https://owasp.org/www-project-top-ten/"),
    ("NIST Computer Security Incident Handling Guide (SP 800-61 Rev. 2)", "https://csrc.nist.gov/pubs/sp/800/61/r2/final"),
    ("NIST Guide to Integrating Forensic Techniques into Incident Response (SP 800-86)", "https://csrc.nist.gov/pubs/sp/800/86/final"),
    ("OWASP Cryptographic Storage Cheat Sheet", "https://cheatsheetseries.owasp.org/cheatsheets/Cryptographic_Storage_Cheat_Sheet.html"),
]

PRACTICE_EXERCISES = {
    "security-foundations": "On your own device, review update, multifactor authentication, and backup settings. Record one improvement and how you will confirm it worked.",
    "account-and-identity-security": "Choose one important account and review its sign-in sessions, recovery methods, and connected apps using the provider's official settings page.",
    "network-security-basics": "Review your own router's configuration through its official administration interface and note any default or unused settings that should be changed.",
    "web-application-security": "Review an application you own or are authorized to assess. Trace one sensitive action from request validation through authorization and safe response handling.",
    "incident-response-primer": "Create a one-page response contact sheet and recovery checklist for a system you own, without using real credentials or secrets.",
    "digital-forensics-fundamentals": "Using a disposable test file, calculate a hash before and after copying it. Record the tool, command, timestamp, and result to practice repeatable documentation.",
    "cryptography-in-practice": "Inspect a service you own or are authorized to review and document its TLS certificate validity and supported protocol configuration using standard browser or provider tools.",
}
