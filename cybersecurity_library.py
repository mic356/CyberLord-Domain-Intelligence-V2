"""Curated, self-contained CyberLord Academy cybersecurity library."""
from academy_questions import ACADEMY_COURSES, ACADEMY_LESSONS, course_lessons

def _chapter(title, sections, key_points, lab, questions):
    return {"title": title, "sections": sections, "key_points": key_points,
            "questions": questions}


def _q(prompt, choices, answer, explanation):
    return {"question": prompt, "choices": choices, "answer": answer,
            "explanation": explanation}


FOUNDATION = [
    _chapter("Security Thinking and the CIA Triad", [
        ("What cybersecurity protects", "Cybersecurity protects people, information, devices, applications and services from unauthorized access, disruption, alteration or destruction. It combines technical safeguards with sound processes, clear responsibility and informed people. A control is useful when it reduces a defined risk without creating greater operational harm."),
        ("Confidentiality, integrity and availability", "Confidentiality limits information to people and systems with a legitimate need. Integrity protects information and system behavior from unauthorized or accidental change. Availability keeps services and data accessible when needed. A single event can affect all three: ransomware may deny availability, alter files and expose stolen information."),
        ("Authenticity, accountability and privacy", "Authenticity gives confidence that a user, message or system is genuine. Accountability connects actions to responsible identities through trustworthy records. Privacy concerns appropriate collection, use, sharing and retention of personal information; it is related to confidentiality but also involves purpose, choice, minimization and rights."),
        ("Risk as a decision aid", "Risk describes uncertainty that can affect objectives. A practical assessment identifies an asset, a threat, a weakness, likelihood, impact and existing controls. Scores are estimates, not facts: use them to compare priorities, communicate assumptions and assign action owners. Treating every finding as equally urgent wastes effort."),
    ], ["State which security property a control protects.", "Distinguish a threat from a vulnerability and from a risk.", "Record assumptions, impact and an accountable risk owner."],
       "Create a small asset register for a fictional clinic. Classify patient records, appointment service, staff laptops and public website. For each, identify one plausible threat, a weakness, business impact and one proportionate safeguard.", [
        _q("An attacker encrypts a shared drive and prevents staff from opening files. Which security objective is most directly affected?", ["Availability", "Non-repudiation", "Data minimization", "Authenticity"], 0, "The immediate effect is that authorized staff cannot use the files, which is an availability failure. Confidentiality or integrity may also be affected depending on what else occurred."),
        _q("A software flaw that could be abused is best described as a:", ["Vulnerability", "Business impact", "Control objective", "Threat actor"], 0, "A vulnerability is a weakness that may be exploited. A threat actor may attempt exploitation; risk depends on likelihood, impact and context."),
        _q("Why should risk ratings record their assumptions?", ["They make estimates interpretable and reviewable", "They guarantee a breach cannot occur", "They remove the need for an owner", "They turn qualitative judgments into certainty"], 0, "Risk estimates depend on context, evidence and assumptions. Recording them helps reviewers understand changes and challenge unsupported precision."),
    ]),
    _chapter("Governance, Policy and Security Programs", [
        ("Governance establishes direction", "Governance assigns decision rights, risk tolerance, oversight and accountability. Leaders approve policy and resources; system owners implement requirements; security specialists advise and monitor; users follow procedures and report concerns. Responsibilities should be explicit and supported by escalation paths."),
        ("Policy, standards, procedures and baselines", "A policy states an organization's intent and mandatory rules. A standard sets measurable requirements. A procedure gives repeatable steps; a guideline offers recommended practice. A baseline records a minimum approved configuration. These artifacts should have owners, scope, review dates, exceptions and change history."),
        ("Risk treatment", "An organization can reduce risk with controls, avoid an activity, transfer some financial consequences, or knowingly accept residual risk. Acceptance requires an authorized owner, rationale, duration and review trigger. Buying insurance does not transfer accountability or prevent operational, legal and reputational harm."),
        ("Frameworks and continuous improvement", "A framework organizes outcomes and practices; it does not automatically certify that an organization is secure. Establish a current profile, identify desired outcomes, prioritize gaps and track evidence. Reassess after business, technology, threat or regulatory changes. Use measures that show risk reduction rather than activity alone."),
    ], ["Assign accountable owners and approval authority.", "Document exceptions, compensating controls and expiry dates.", "Measure outcomes and revisit risk as the organization changes."],
       "Draft a one-page policy exception record for a legacy application. Include business owner, affected data, risk, compensating safeguards, approval, expiry date and remediation plan.", [
        _q("Who should formally accept a significant business risk?", ["An authorized business risk owner", "Any developer who notices it", "The external auditor", "The newest employee"], 0, "The accountable owner with suitable authority accepts residual risk. Technical teams can assess and recommend controls but cannot automatically accept business exposure."),
        _q("What is the main purpose of a security baseline?", ["Define a minimum approved configuration", "Describe every incident response step", "Replace asset ownership", "Guarantee compliance in every jurisdiction"], 0, "A baseline provides a documented minimum configuration that can be deployed and checked consistently."),
        _q("A control count is a weak performance measure because it may:", ["Show activity without showing risk reduction", "Prove all systems are available", "Make ownership unnecessary", "Replace evidence"], 0, "Counting controls does not demonstrate that they are effective, correctly deployed or reducing material risk."),
    ]),
    _chapter("Asset Management, Classification and Data Handling", [
        ("Know what exists", "Asset management tracks hardware, software, cloud services, identities, information, vendors and business processes. Record owner, purpose, location, dependencies, sensitivity, lifecycle state and recovery needs. Discovery must include unmanaged devices and external services, not only items in a purchasing system."),
        ("Classification makes handling concrete", "A classification scheme groups data by the harm caused by exposure, alteration or loss. Labels are useful only when paired with handling rules for access, storage, encryption, transfer, retention and disposal. Use the least complicated scheme staff can apply consistently."),
        ("Minimize and protect data", "Collect only what a stated purpose needs. Limit access, log sensitive use appropriately, encrypt data in transit and at rest where warranted, define retention and securely dispose of expired records. Data copies, exports, logs and backups inherit relevant protection needs."),
        ("Lifecycle and ownership", "Assign an owner from creation through retirement. Review whether assets remain needed, supported and authorized. Decommission accounts, keys, endpoints and vendor connections when their purpose ends, and verify that records and backups follow retention requirements."),
    ], ["Inventory assets and dependencies with accountable owners.", "Link classifications to specific handling requirements.", "Control copies, retention and secure disposal."],
       "Classify a fictional customer-support dataset and map every location it appears: production database, analytics export, support attachment, log, backup and test environment. Propose access and retention rules for each.", [
        _q("Why must a data export receive protection similar to its source?", ["It may contain the same sensitive information", "Exports are always encrypted automatically", "It is no longer data", "It cannot be copied"], 0, "A copy can preserve the same sensitivity and business impact as the original. Its storage, access and retention need appropriate safeguards."),
        _q("A reliable asset inventory should include:", ["Owner, purpose, dependencies and lifecycle state", "Only the device model", "Only assets purchased this month", "Only assets with known vulnerabilities"], 0, "Ownership and dependencies support prioritization, response and recovery. Limiting an inventory to hardware or vulnerabilities leaves major blind spots."),
        _q("Data minimization means:", ["Collect and retain only what the defined purpose requires", "Delete every backup immediately", "Allow all employees to view data", "Keep information forever in case it is useful"], 0, "Minimization reduces exposure by limiting collection, copies and retention to justified needs."),
    ]),
]

IDENTITY = [
    _chapter("Identity, Authentication and Password Security", [
        ("Identification, authentication and authorization", "Identification claims an identity; authentication verifies evidence for the claim; authorization decides permitted actions. Accounting records relevant activity. These functions are distinct: successful login does not imply permission to read every record."),
        ("Passwords and password managers", "Long, unique passwords reduce reuse and guessing risk. A password manager can generate and store them. Services should store passwords using an appropriately configured, salted, slow password-hashing function; plaintext and fast general-purpose hashes are unsuitable. Reset workflows deserve protections comparable to login."),
        ("Multifactor authentication", "MFA combines different factor types: something known, possessed or inherent. Two passwords are not two factors. Security keys and passkeys can resist phishing because authentication is bound to the legitimate service; SMS codes are more exposed to interception and number-transfer attacks. Number matching can reduce accidental approval but remains vulnerable to some relay attacks."),
        ("Federation and single sign-on", "Federation lets a trusted identity provider assert authentication to a service. It improves central policy and offboarding but makes the identity provider a high-value dependency. Validate issuer, audience, signature, expiry and redirect handling. Protect recovery and administrative accounts with stronger controls."),
        ("Account lifecycle", "Provision access from a documented role and business need, review it periodically and promptly revoke it when the role ends. Separate privileged and everyday accounts. Use just-in-time elevation where practical, strong admin authentication, approval and session logging."),
    ], ["Separate authentication from authorization.", "Use unique credentials and phishing-resistant MFA when available.", "Review privileged access and remove it when no longer needed."],
       "Design a secure joiner-mover-leaver workflow for a small company. Include approval, role changes, privileged access, contractor expiry, emergency access and verification that access was actually removed.", [
        _q("Which option is phishing-resistant when correctly deployed?", ["A service-bound passkey", "A reused password", "A code sent by SMS", "A password hint"], 0, "Passkeys use cryptographic credentials bound to the legitimate service origin, helping prevent credential replay on a lookalike site."),
        _q("A user logs in successfully but requests another user's private record. Which control decides whether that is allowed?", ["Authorization", "Identification", "Password hashing", "Availability"], 0, "Authorization checks whether the authenticated identity may perform the requested action on that specific object."),
        _q("Why separate privileged and everyday accounts?", ["It reduces exposure of administrative authority during routine use", "It makes all actions anonymous", "It removes the need for MFA", "It automatically patches endpoints"], 0, "Using a lower-privilege account for routine work reduces the chance that ordinary browsing or malware receives administrative authority."),
    ]),
    _chapter("Authorization and Access Control", [
        ("Least privilege and default deny", "Grant only the access needed for an approved task and deny access unless an explicit rule allows it. Review permissions against real workflows. Emergency exceptions should be limited, logged and time-bound."),
        ("RBAC, ABAC and relationship-based decisions", "Role-based control maps permissions to job functions. Attribute-based control evaluates attributes such as department, data sensitivity, device state or time. Relationship-based authorization considers links such as owner, team membership or delegated relationship. Many systems combine these models."),
        ("Object-level and tenant isolation", "Check authorization for every request and object on the server. Never trust a record identifier merely because it is difficult to guess or hidden in the interface. In multi-tenant systems derive tenant context from a verified identity and enforce it consistently in queries and background jobs."),
        ("Separation of duties", "Split high-impact responsibilities so no single actor can complete an inappropriate sensitive workflow without independent review. Design the workflow to prevent self-approval and retain evidence of meaningful review."),
        ("Review and test", "Test unauthenticated, horizontal and vertical access boundaries using accounts and data you are authorized to use. Include APIs, exports, background tasks, caches, direct object references and administrative paths. Verify deny behavior and audit events."),
    ], ["Authorize on the server for every action and object.", "Enforce tenant boundaries in data access paths.", "Make role and exception reviews evidence-based."],
       "For a fictional invoice API, draw the authorization rules for a customer, support agent and finance manager. Write safe expected outcomes for reading another tenant's invoice, changing ownership and exporting records.", [
        _q("A user changes an invoice number in a URL and sees another customer's record. This most directly indicates:", ["Broken object-level authorization", "Strong encryption", "Secure session rotation", "Data minimization"], 0, "The service failed to verify permission for the requested object. Identifier secrecy is not an authorization control."),
        _q("What does default deny mean?", ["Access is blocked unless an explicit rule permits it", "Every user is an administrator", "Only network traffic is checked", "Logs are disabled by default"], 0, "Default deny makes permission explicit and limits accidental access from missing or misconfigured rules."),
        _q("Why is tenant context important in database queries?", ["It helps ensure each customer can access only their own records", "It replaces authentication", "It encrypts all network traffic", "It removes all need for backups"], 0, "Consistent tenant scoping prevents cross-customer data exposure across ordinary queries, exports and background work."),
    ]),
    _chapter("Secure Sessions, Tokens and Recovery", [
        ("Session lifecycle", "Use unpredictable session identifiers, protect them in secure cookies and rotate them after authentication or privilege changes. Expire sessions according to risk, provide server-side revocation where needed and avoid exposing tokens in URLs, logs or analytics."),
        ("Cookie protections", "Secure cookies travel only over HTTPS; HttpOnly prevents ordinary script access; SameSite limits some cross-site sending. These attributes complement, rather than replace, CSRF protection and safe authorization. Scope cookies narrowly where practical."),
        ("Access and refresh tokens", "Limit token audience, privileges and lifetime. Store browser credentials in a design appropriate to the application threat model. Validate issuer, signature, audience, expiry and intended use. Rotate refresh credentials and detect reuse where supported; never accept an unsigned or wrong-audience token."),
        ("Recovery is part of authentication", "Account recovery should be resistant to guessing, social engineering and insecure fallback channels. Notify users about recovery changes, verify identity proportionately, rate-limit attempts and revoke prior sessions when compromise is suspected."),
    ], ["Rotate and revoke credentials at meaningful lifecycle events.", "Validate token signature and intended audience.", "Protect recovery as carefully as normal sign-in."],
       "Build a session threat checklist for a web application: login, privilege elevation, logout, password change, account recovery, stolen cookie report, shared device and idle timeout.", [
        _q("What does the Secure cookie attribute do?", ["Restricts cookie transmission to secure HTTPS connections", "Encrypts data in the database", "Prevents every cross-site request", "Proves the user is an administrator"], 0, "Secure helps ensure a browser sends the cookie only over secure transport. It does not replace access checks or CSRF defenses."),
        _q("A token has a valid signature but the wrong audience. The resource should:", ["Reject it", "Accept it because the signature is valid", "Extend its expiry", "Log it as an administrator"], 0, "Signature validity establishes integrity from a trusted issuer, but audience validation confirms the token was intended for this resource."),
        _q("Why rotate a session after successful login?", ["To reduce session fixation risk", "To shorten the user's password", "To avoid authorization checks", "To disable logging"], 0, "Rotating the identifier prevents an attacker-controlled pre-authentication session identifier from persisting into the authenticated session."),
    ]),
]

NETWORKS = [
    _chapter("Networking Fundamentals for Security", [
        ("How communication is layered", "Network models separate concerns. Link layers deliver frames on a local segment; IP routes packets between networks; transport protocols provide communication between endpoints; application protocols define services such as web, name resolution and email. Encapsulation adds headers as data moves through layers."),
        ("Addressing and routing", "IPv4 and IPv6 addresses identify interfaces or destinations; subnetting groups addresses and defines local routing boundaries. A default gateway forwards traffic to other networks. NAT changes address mappings but is not a firewall or a substitute for host controls."),
        ("TCP, UDP and ports", "TCP provides ordered, reliable byte streams with connection state. UDP sends datagrams without those transport guarantees. Ports identify application endpoints on a host. A listening port signals a service, not automatically a vulnerability; identify the process, exposure and configuration."),
        ("DNS and web traffic", "DNS maps names to records and relies on recursive resolution and caching. HTTPS protects traffic between endpoints when certificate validation is correct; it does not make an unsafe endpoint trustworthy or hide every traffic characteristic. Proxies and gateways create important trust boundaries."),
    ], ["Trace a request through name resolution, routing and service handling.", "Distinguish network segmentation from address translation.", "Investigate service identity and exposure, not just port numbers."],
       "Draw the path from a staff laptop to an internal application hosted in a cloud network. Mark DNS, gateway, firewall, identity check, application tier and data store; identify what evidence you would collect at each boundary.", [
        _q("What does a TCP port identify in combination with an IP address?", ["An application endpoint", "A user's job title", "A data classification", "A cryptographic key"], 0, "The address identifies a host interface and the port directs transport traffic to a listening application endpoint."),
        _q("Network address translation primarily:", ["Maps address and sometimes port information", "Authenticates every user", "Encrypts every packet", "Proves an application is patched"], 0, "NAT changes address mappings. It may affect exposure but is not a complete firewall, authentication or encryption solution."),
        _q("Why does HTTPS not prove a site is safe?", ["It protects a connection to the identified site but says nothing by itself about the site's intent", "It cannot encrypt traffic", "It removes certificate validation", "It guarantees the server has no vulnerabilities"], 0, "Transport security helps protect communication and authenticate a domain under certificate rules; malicious or compromised sites can also use HTTPS."),
    ]),
    _chapter("Network Defense, Firewalls and Segmentation", [
        ("Defensible architecture", "Use explicit trust boundaries between user devices, servers, management planes, third-party connections and sensitive data. Reduce unnecessary routes and services. Document allowed flows by source, destination, purpose, identity and owner."),
        ("Firewall policy", "A firewall enforces rules at network boundaries or on hosts. Prefer specific, documented rules; remove stale exceptions; log useful decisions; and test both permitted and denied paths. An allow rule should have an owner, purpose and review date."),
        ("Segmentation and zero trust", "Segmentation limits unnecessary communication and can reduce lateral movement. Zero trust is a continuous approach to verifying identity, device context and resource policy; it is not a product or a claim that a network has no trust. Protect management access separately."),
        ("Wireless and remote access", "Use modern wireless security and change default administration credentials. Prefer managed, authenticated remote access with strong MFA, restricted routes and device health requirements. Retire exposed management interfaces and avoid broad network access when a specific application can be securely published."),
    ], ["Document purpose and ownership for every network rule.", "Separate user, server, management and sensitive-data paths.", "Review remote access and segmentation as systems change."],
       "Create a simple allow-flow matrix for an online shop with public web, application, database, admin and backup networks. Explain which connections are required and which should be denied and logged.", [
        _q("What is a practical benefit of network segmentation?", ["Limiting unnecessary reach and lateral movement", "Guaranteeing no phishing occurs", "Making patching unnecessary", "Removing the need for identity controls"], 0, "Segmentation can constrain paths between systems, limiting the spread and impact of compromise when correctly designed and monitored."),
        _q("A firewall rule has no known owner or current purpose. The best next step is to:", ["Review evidence and business need before retaining or removing it", "Allow all traffic", "Copy it to every environment", "Disable all logging permanently"], 0, "Rules require accountable ownership and a validated purpose. Review avoids both unsafe stale access and accidental service interruption."),
        _q("Zero trust is best described as:", ["Continuous identity and context-based access decisions", "A network with no trust relationships at all", "A single firewall product", "A replacement for backups"], 0, "Zero trust describes a security approach that verifies access to resources using identity and context rather than assuming trust from network location."),
    ]),
    _chapter("Monitoring, Packet Analysis and Network Troubleshooting", [
        ("Telemetry sources", "Useful monitoring combines endpoint events, identity provider logs, DNS, firewalls, network flow, cloud audit events and application records. Normalize timestamps and identities, preserve event source and know collection gaps. More data is not automatically better if it lacks context or overwhelms response."),
        ("Flows versus packet captures", "Flow records summarize communication endpoints, timing, direction and volume. Packet captures preserve protocol details but may contain sensitive content and are harder to retain safely. Use narrow scope and approved access; encrypted payloads still reveal metadata."),
        ("Build an investigation timeline", "Correlate events using reliable time sources, request identifiers, host and user identities. Separate observed events from hypotheses. Check whether the same pattern is normal for that business process and whether telemetry has been altered or lost."),
        ("Troubleshooting safely", "Start with the least disruptive checks: configuration, service health, routes, DNS, certificate state and logs. Define a rollback plan before changing production firewall or routing policy. Coordinate tests with system owners and avoid intrusive traffic outside approved scope."),
    ], ["Preserve source, timestamp, identity and collection context.", "Use the narrowest useful packet capture scope.", "Treat an alert as a hypothesis to validate, not a conclusion."],
       "Analyze a fictional timeline where a workstation makes unusual DNS requests shortly before an unfamiliar sign-in. Identify additional evidence needed, benign explanations and a safe containment decision process.", [
        _q("What is the main advantage of flow data over a full packet capture?", ["It can summarize communications with less payload detail", "It always proves user intent", "It contains all application content", "It cannot contain personal information"], 0, "Flow records often provide useful traffic metadata with lower volume and less payload exposure, though metadata can still be sensitive."),
        _q("An alert should initially be treated as:", ["A lead requiring contextual validation", "Proof of a confirmed breach", "A reason to delete logs", "An automatic reason to shut down every system"], 0, "Detection signals can be false positives or incomplete. Analysts validate them with context and additional evidence before taking proportionate action."),
        _q("Why synchronize system clocks?", ["It improves event correlation across systems", "It encrypts log files", "It replaces identity management", "It prevents packet loss"], 0, "Accurate, consistent timestamps help investigators reconstruct event order and correlate activity across sources."),
    ]),
]

CRYPTO = [
    _chapter("Cryptography, Encryption and Key Management", [
        ("Core building blocks", "A cryptographic hash maps input to a fixed-length digest and helps detect changes; it does not hide the input. A MAC provides integrity and authenticity to parties sharing a secret. A digital signature lets a private key sign data and a corresponding public key verify it. Encryption protects confidentiality when keys are protected."),
        ("Symmetric and public-key cryptography", "Symmetric encryption uses a shared secret and is efficient for bulk data. Public-key methods use related keys for signatures or key establishment. Secure systems combine established algorithms and protocols with correct nonce, padding, certificate and key handling."),
        ("Passwords are not encryption keys by default", "Passwords have limited and uneven entropy. Password storage uses a unique salt and a deliberately expensive password-hashing function. Application encryption should use a maintained cryptographic library and a documented key derivation or key management design."),
        ("Key lifecycle", "Generate keys using secure randomness; restrict and monitor access; separate duties; protect backups; rotate when policy or exposure warrants; revoke compromised keys; and securely retire material. Never hard-code secrets in source, publish them in logs or assume environment variables alone solve access control."),
        ("Transport and certificates", "TLS protects a connection when protocol negotiation, certificate chain, hostname and expiry are validated. A valid certificate establishes control of a domain under a trust model; it does not guarantee trustworthy content. Avoid disabling certificate checks to make an integration work."),
    ], ["Select primitives for their intended purpose.", "Protect keys and verification paths throughout their lifecycle.", "Never ignore certificate or signature validation failures."],
       "Review a fictional design that stores passwords with a fast unsalted hash and encrypts customer exports using a key embedded in the application. Identify the distinct failures and propose a managed redesign.", [
        _q("Which mechanism is designed to verify data integrity with a shared secret?", ["Message authentication code", "Compression", "NAT", "Plain hashing alone against an active attacker"], 0, "A MAC uses a secret key to provide integrity and authenticity between parties that share the key."),
        _q("Why is a unique salt used for each stored password?", ["It makes identical passwords produce distinct stored values and impedes precomputed attacks", "It decrypts passwords for administrators", "It removes the need for a password hash", "It guarantees passwords cannot be guessed"], 0, "Unique salts prevent identical passwords from sharing the same stored hash and make generic precomputation less effective."),
        _q("A TLS client should respond to a hostname mismatch by:", ["Rejecting the connection and investigating the cause", "Disabling verification permanently", "Sending the password anyway", "Trusting any certificate with a familiar logo"], 0, "Hostname validation helps confirm that the certificate is intended for the service being contacted. Disabling it removes an important authentication check."),
    ]),
]

APPSEC = [
    _chapter("Secure Software Development and Threat Modeling", [
        ("Build security into the lifecycle", "Translate business, privacy and security needs into requirements before implementation. Threat-model important changes, select controls, review code, test behavior and track remediation through release. Security is shared across product, engineering, operations and the people accountable for risk."),
        ("Threat modeling", "Define system scope, data flows, trust boundaries, assets, actors and assumptions. Explore threats such as spoofing, tampering, repudiation, information disclosure, denial of service and privilege escalation. Prioritize realistic scenarios by impact and likelihood; assign owners and verify mitigations."),
        ("Safe input and output", "Validate input on the server using allowlisted formats and limits. Use parameterized queries for database operations, safe APIs for command invocation and context-aware encoding for output. Input validation does not replace output encoding or authorization."),
        ("Errors, secrets and dependencies", "Return generic user-facing errors while retaining useful, access-controlled diagnostics. Never log passwords, session secrets or private keys. Pin and track dependencies, review provenance and advisories, patch according to risk, and remove unused packages."),
        ("Release and configuration", "Separate development and production secrets, disable debug mode, use least-privilege service identities, restrict administrative interfaces, enforce secure headers and verify deployment configuration. A secure build can be undermined by an exposed secret or unsafe production setting."),
    ], ["Map data flows and trust boundaries before testing.", "Use parameterized queries and contextual output encoding.", "Review dependencies, secrets and deployed configuration."],
       "Threat-model a password-reset feature. Draw the flow from request through token creation, delivery, validation and password update. Identify abuse cases, rate limits, token lifetime, logging risks and recovery notifications.", [
        _q("Which practice best prevents SQL injection in a database query?", ["Parameterized queries", "Hiding the database name", "Removing every space from user input", "Returning a custom error"], 0, "Parameterized queries keep data separate from executable SQL syntax, preventing input from being interpreted as query structure."),
        _q("Where should a security check for access to a private object occur?", ["On the server for each requested operation", "Only in a hidden browser button", "Only when the account is created", "Only in a marketing page"], 0, "Client-side controls can be bypassed. The server must enforce authorization for each sensitive operation and object."),
        _q("Threat modeling is most useful when it:", ["Identifies realistic abuse cases and assigns mitigations", "Guarantees that no bug will exist", "Replaces testing", "Lists tools without system context"], 0, "Threat modeling connects architecture and business context to plausible attack scenarios, decisions and verifiable safeguards."),
    ]),
    _chapter("Web Application Security: Common Weaknesses and Defenses", [
        ("Injection", "Injection occurs when untrusted input changes the meaning of a query, command or expression. Use structured APIs, parameterized queries, strict input constraints and least-privilege service accounts. Avoid constructing executable statements by concatenating user-controlled text."),
        ("Cross-site scripting", "Cross-site scripting happens when attacker-controlled content executes in another user's browser. Encode output for its exact context, avoid unsafe DOM sinks, sanitize rich text with a maintained allowlist and apply a carefully designed content security policy as defense in depth."),
        ("Cross-site request forgery", "CSRF abuses a browser's tendency to attach credentials to requests. Use anti-CSRF tokens and suitable SameSite cookies for state-changing browser actions; verify origin signals where appropriate. GET requests should not perform sensitive state changes."),
        ("Access-control failures", "Users must not obtain another user's records or higher privileges by changing a request parameter. Check object-level ownership and policy on the server, protect administrative functions and test tenant isolation in APIs and indirect workflows."),
        ("File handling and deserialization", "Set upload size and type limits, inspect content rather than trusting a filename, store uploads outside executable paths, use generated names and apply malware scanning where appropriate. Avoid unsafe deserialization of untrusted data and keep parsers patched."),
        ("Business logic and error handling", "Abuse can exploit valid operations in an invalid sequence, such as applying a discount repeatedly or approving one's own payment. Model invariants and state transitions, enforce them server-side and test concurrency, replay and boundary cases."),
    ], ["Encode output for the context where it is rendered.", "Treat authorization and business logic as server responsibilities.", "Design upload and state-transition paths explicitly."],
       "Review a fictional shopping-cart flow. Create safe test cases for price tampering, repeated coupons, order ownership, CSRF, stored comments, upload validation and concurrent payment confirmation. Use only an authorized test environment.", [
        _q("Why is output encoding context-specific?", ["HTML, JavaScript, URL and attribute contexts interpret special characters differently", "Encoding is only a performance option", "All output contexts use the same grammar", "It replaces authorization"], 0, "Safe output handling depends on the grammar into which data is placed; an encoding safe for one context may be unsafe for another."),
        _q("Which request should normally avoid changing application state?", ["GET", "POST", "A signed administrative action", "A queued transaction"], 0, "GET is intended for retrieval and may be triggered by crawlers or cross-site navigation. State-changing actions need appropriate methods and safeguards."),
        _q("Why inspect an uploaded file's actual content?", ["A filename or browser-supplied content type can be misleading", "The filename proves the author is trusted", "All uploads are automatically safe", "Content inspection removes the need for access control"], 0, "Clients can provide deceptive names and media types. Validation should use multiple signals and safe storage and processing controls."),
    ]),
]

OPS = [
    _chapter("Endpoint, Server and Mobile Device Security", [
        ("Establish a manageable baseline", "Use supported operating systems, secure boot where practical, full-disk encryption, automatic security updates, host firewalls and centrally managed endpoint protection. Standardize configurations and monitor drift rather than relying on an installation checklist alone."),
        ("Reduce privileges and attack surface", "Remove unnecessary software and services, restrict local administrator rights, use application controls where feasible and separate administrative workflows. Protect remote management with MFA, network restrictions and recorded access."),
        ("Mobile and portable devices", "Protect devices with strong unlock controls, encryption, supported software, remote lock and wipe capabilities, and work-profile separation where suitable. Define safe handling of lost devices and avoid collecting more personal information than device management requires."),
        ("Servers and workloads", "Use minimal supported images, managed secrets, restricted service identities, network segmentation and verified backups. Track operating system and application ownership. Containers and virtual machines still depend on host, image, identity and runtime configuration."),
    ], ["Use supported, managed configurations and monitor drift.", "Separate administration from everyday work.", "Protect mobile data and remote management paths."],
       "Create a hardening baseline for a fictional remote laptop fleet. Include enrollment, encryption, updates, local admin, endpoint monitoring, device loss, contractor access and compliance exceptions.", [
        _q("Why reduce local administrator access?", ["It limits the damage from compromised user processes", "It makes the device anonymous", "It stops every phishing email", "It replaces endpoint monitoring"], 0, "Least privilege limits what malware or mistakes running as a user can change, though additional safeguards remain necessary."),
        _q("A container image is secure solely because it is isolated. True or false?", ["False; host, image, identity and runtime configuration still matter", "True; isolation removes all risk", "True; images never contain vulnerabilities", "False; containers cannot be used"], 0, "Containers add isolation but rely on the underlying host, image contents, runtime, secrets and permissions."),
        _q("A lost encrypted laptop should still be reported promptly because:", ["Credentials, sessions or data exposure may remain possible", "Encryption always fails", "Device management has no value", "Reporting deletes evidence"], 0, "Encryption helps protect stored data, but prompt reporting enables session revocation, device response and assessment of other exposed credentials."),
    ]),
    _chapter("Vulnerability Management and Secure Configuration", [
        ("Findings need context", "A scanner reports a possible weakness, not automatically a confirmed exploitable risk. Validate the affected asset, exposure, version, compensating controls and business importance. Check vendor advisories and avoid disruptive tests without authorization."),
        ("Prioritize by risk", "Consider severity, exploit evidence, internet exposure, privilege, affected data, asset criticality and available mitigations. A vulnerability's score is one input, not the complete business decision. Set a remediation owner, target date and escalation threshold."),
        ("Patch and configuration process", "Inventory supported software, test changes proportionately, deploy through managed channels and verify installation. Where a patch cannot be applied, reduce exposure with a documented compensating control and expiry date. Secure configuration reviews should account for drift and exceptions."),
        ("Measure remediation", "Track time to validate, remediate and verify high-risk findings; monitor recurring root causes and unsupported assets. Close a finding only after checking the deployed state and evidence. Feed recurring problems into build standards and purchasing decisions."),
    ], ["Confirm the affected asset and exposure before action.", "Prioritize with business context and exploitability.", "Verify remediation in the deployed environment."],
       "A critical-scored issue affects an isolated test host, while a moderate-scored flaw affects an internet-facing payment service. Create a defensible triage decision using impact, exposure, exploitation, mitigation and ownership.", [
        _q("A scanner finding should first be:", ["Validated against the asset and its context", "Assumed to be exploitable in every environment", "Deleted from the report", "Fixed by disabling monitoring"], 0, "Validation confirms scope and context, allowing the organization to prioritize real exposure and avoid unsafe or unnecessary changes."),
        _q("When a patch is temporarily unavailable, a sound interim action is:", ["Documented compensating controls with an owner and expiry", "Permanent untracked acceptance", "Turning off all logs", "Ignoring internet exposure"], 0, "A compensating control reduces exposure while preserving accountability, review and a plan for the underlying remediation."),
        _q("A remediation ticket should close when:", ["The deployed fix is verified with evidence", "The team has discussed it", "The scanner was removed", "The asset owner is unknown"], 0, "Verification confirms the issue was resolved in the actual deployed environment, not merely planned or changed in source."),
    ]),
    _chapter("Logging, SIEM and Security Operations", [
        ("Collect events that support decisions", "Define logging needs around detection, investigation, accountability and operational health. Capture relevant authentication, privilege, configuration, data access and security events while minimizing sensitive content. Protect logs from alteration and unauthorized access."),
        ("Detection engineering", "A detection rule should describe the behavior, data sources, expected limitations, severity rationale, triage steps, owner and test method. Tune for meaningful coverage, not an attractive alert count. Reassess rules after changes to systems or attacker behavior."),
        ("Triage and escalation", "Record alert context, affected identities and assets, confidence, potential impact and next evidence needed. Enrich with known business activity and related telemetry. Escalate promptly when impact, uncertainty or containment decisions exceed analyst authority."),
        ("Response quality", "Use runbooks as decision support, not blind automation. Preserve evidence, document decisions and respect privacy and legal requirements. Track detection gaps and false negatives from exercises and incidents; improve the process without punishing good-faith reporting."),
    ], ["Log useful events while minimizing secrets and personal data.", "Give detections testable purpose, owner and triage steps.", "Escalate decisions proportionately and document evidence."],
       "Design a detection use case for repeated failed sign-ins followed by successful access from a new device. Specify fields, benign explanations, triage steps, containment authority and a safe test.", [
        _q("What makes a detection rule operationally useful?", ["Defined purpose, data sources, owner, triage and test method", "Maximum possible alert volume", "No documented limitations", "An undocumented script"], 0, "Operational detections need context and maintainers, a repeatable response path and a way to measure whether the logic works."),
        _q("Why should logs avoid secrets?", ["Log access and retention can expose copied credentials", "Logs are never stored", "Secrets improve alert accuracy", "Passwords cannot be replayed"], 0, "Logs are often broadly searchable and retained. A secret copied into them may be exposed to more people and persist longer than intended."),
        _q("An analyst lacks authority to isolate a critical production system. The proper response is to:", ["Escalate quickly through the defined decision path", "Silently make an irreversible change", "Ignore the alert", "Delete the evidence"], 0, "Escalation ensures a properly authorized decision maker can weigh containment, safety and business continuity promptly."),
    ]),
]

RESPONSE = [
    _chapter("Incident Response and Digital Forensics", [
        ("Prepare before incidents", "Define incident authority, communications, service-provider contacts, evidence handling, backup access, decision thresholds and tested playbooks. Practice realistic scenarios with technical and business leaders. Preparation reduces delay and prevents avoidable evidence loss."),
        ("Detect, analyze and scope", "Preserve relevant evidence, validate the signal and identify affected identities, systems, data and time range. Build a sourced timeline and distinguish confirmed observations from hypotheses. Consider whether logs or credentials may be compromised."),
        ("Contain without destroying options", "Containment may mean revoking sessions, disabling credentials, isolating a host or blocking a path. Choose actions proportionate to impact and uncertainty. Preserve volatile or unique evidence when feasible, and coordinate changes with owners."),
        ("Eradicate and recover", "Remove the cause, close access paths, reset exposed secrets and rebuild from a trusted baseline where necessary. Restore in stages, verify integrity, monitor for recurrence and confirm business owners can safely resume operations."),
        ("Evidence integrity and reporting", "Record authorization, collector, source, time zone, tool, method, hashes and every transfer. Keep originals protected, use verified working copies and report limitations. Follow applicable policies, privacy requirements and legal counsel for sensitive investigations."),
        ("Learn and improve", "After recovery, identify control gaps, root causes and effective decisions. Assign improvements, owners and due dates. Share lessons appropriately, protect affected people and test whether corrective actions actually reduce recurrence."),
    ], ["Prepare decision authority and communications before an event.", "Separate facts from hypotheses and preserve a sourced timeline.", "Recover from trusted states and verify before returning to service."],
       "Run a tabletop for a compromised staff mailbox. Work through detection, session revocation, forwarding rules, affected data, internal communications, evidence, recovery and follow-up actions.", [
        _q("What is the value of preserving an incident timeline with sources?", ["It makes decisions and event sequence reviewable", "It proves an alert was malicious", "It eliminates the need for evidence", "It automatically reports to every regulator"], 0, "A sourced timeline helps investigators reason about sequence, confidence, gaps and decisions without treating assumptions as facts."),
        _q("What is a sound recovery principle after compromise?", ["Restore from a known-good state, verify and monitor", "Reconnect everything immediately", "Reuse exposed credentials", "Delete all monitoring"], 0, "A trusted restoration combined with verification and increased monitoring reduces the chance of returning to a compromised state."),
        _q("Why document evidence transfers?", ["To preserve accountability and confidence in evidence handling", "To make evidence public", "To change file contents", "To avoid authorization"], 0, "A chain-of-custody record documents who handled evidence, when and how, supporting integrity and review."),
    ]),
]

CLOUD = [
    _chapter("Cloud Security and Shared Responsibility", [
        ("Understand the service model", "Cloud customers and providers divide responsibilities differently across infrastructure, platform and software services. The provider's security of underlying services does not automatically secure customer identities, data, configuration, workloads or application logic."),
        ("Identity is the control plane", "Use federated workforce identity, strong MFA, short-lived credentials and least-privilege roles. Separate human, workload and emergency identities. Review trust relationships and remove unused keys. Avoid broad wildcard permissions and long-lived access keys."),
        ("Configuration and exposure", "Inventory accounts, projects, regions, networks, storage and managed services. Restrict public access explicitly, encrypt sensitive data, log administrative changes and use policy-as-code or configuration monitoring to detect drift."),
        ("Workload and data protection", "Build from trusted images, scan dependencies, isolate services, store secrets in appropriate managed systems and plan backups across failure domains. Validate restore capability and access boundaries. Cloud snapshots and logs may contain sensitive data too."),
        ("Resilience and exit planning", "Define recovery objectives, service dependencies, provider contacts and regional or account failure assumptions. Test recovery without relying on the same compromised identity plane. Understand portability, data export and contract responsibilities."),
    ], ["Know which party owns each control and verify it.", "Prefer short-lived least-privilege workload identity.", "Monitor configuration drift and test independent recovery."],
       "Review a fictional cloud account with public storage, an administrator key embedded in a build script and no restore test. Rank corrective actions and describe evidence that would prove each fix.", [
        _q("In a managed cloud service, the customer remains responsible for:", ["Its identities, data and service configuration", "Every physical component in all cases", "No security controls", "Only the provider's marketing statements"], 0, "Shared responsibility varies, but customers retain important responsibility for identity, data, configuration and application use."),
        _q("Why prefer short-lived workload credentials?", ["They reduce the period of exposure if credentials leak", "They remove the need for authorization", "They make every cloud resource public", "They prevent configuration drift"], 0, "Short lifetimes reduce the window in which a stolen credential can be reused, especially when combined with least privilege and monitoring."),
        _q("A backup is useful when it is:", ["Recoverable within the needed objectives and protected from compromise", "Merely listed in a dashboard", "Stored with unrestricted access", "Never tested"], 0, "A backup must be accessible, intact, appropriately protected and recoverable in a tested time and point objective."),
    ]),
]

DATA = [
    _chapter("Data Protection, Privacy and Business Continuity", [
        ("Protect information throughout its life", "Data protection spans creation, use, sharing, storage, archival and disposal. Map where sensitive data flows, who can access it, what systems process it and which partners receive it. Build controls into contracts and technical integration points."),
        ("Privacy by design", "Define a lawful and understandable purpose, minimize collection, limit reuse, support appropriate user rights and retain records only as required. Restrict access and sharing, assess high-impact processing and handle incidents through an accountable privacy process."),
        ("Backup design", "Set recovery point and recovery time objectives based on business impact. Keep protected, separated or immutable copies where appropriate. Restrict deletion and administration rights, monitor backup jobs and regularly perform realistic restore exercises."),
        ("Continuity and disaster recovery", "Business continuity prioritizes critical processes and acceptable downtime; disaster recovery restores technology and information. Identify dependencies, alternate procedures, people, facilities, communications and vendor commitments. Exercise plans and document gaps."),
        ("Resilience under ransomware", "Prevent, detect, contain, eradicate and recover with tested identity controls, segmentation, endpoint monitoring, protected backups and clear authority. Do not assume paying a ransom restores operations, preserves confidentiality or meets legal obligations."),
    ], ["Map data flows, purposes and third-party sharing.", "Set recovery objectives and verify actual restoration.", "Protect backups and test response dependencies."],
       "For a fictional online learning platform, map student data, payment tokens, support records and learning progress. Assign purpose, access, retention, backup and breach-response responsibilities.", [
        _q("A recovery point objective describes:", ["The maximum tolerable data loss measured in time", "The number of firewall rules", "The time to answer every support email", "The encryption algorithm"], 0, "RPO describes how much data loss, expressed as time, a business process can tolerate after disruption."),
        _q("Why perform restore exercises?", ["They verify that backups are usable within recovery needs", "They prove no incident can occur", "They delete the original data", "They replace incident response"], 0, "Restore testing confirms that backup data, credentials, procedures and dependencies work in practice."),
        _q("Privacy by design begins with:", ["A defined purpose and data minimization", "Collecting everything indefinitely", "Open access for every team", "Removing user notices"], 0, "A clear purpose and minimized collection make it possible to design proportionate access, retention and user protections."),
    ]),
]

HUMAN = [
    _chapter("Social Engineering, Phishing and Fraud Defense", [
        ("Understand manipulation", "Social engineering exploits trust, urgency, authority, fear, curiosity or routine. Threats arrive through email, messaging, voice, video, help desks, physical access and compromised legitimate accounts. Strong technical controls should support, not shame, people who ask questions."),
        ("Recognize suspicious requests", "Check the actual sender and destination, unexpected urgency, secrecy, unusual payment changes, credential requests and mismatched domains. A familiar display name, polished writing, caller ID or real employee account is not proof of legitimacy."),
        ("Verify through a separate trusted channel", "For payment changes, MFA approvals, sensitive data and urgent requests, contact the requester using a known independent method. Follow documented approval and dual-control processes. Never use contact details supplied only in the suspicious message."),
        ("Report and contain", "Provide an easy reporting path without punishment. If someone enters a password or approves an unexpected prompt, contact the security team quickly using a trusted channel. Revoke sessions, reset credentials, preserve the message and assess impact."),
        ("Defend against modern impersonation", "Synthetic voice and video can increase plausibility but do not change verification principles. Use challenge procedures, callback numbers, signed workflows and out-of-band confirmation for high-impact decisions. Treat unexpected MFA prompts as potential compromise."),
    ], ["Verify high-impact requests independently.", "Make reporting fast, clear and non-punitive.", "Treat unexpected MFA prompts as a warning."],
       "Design an employee playbook for a video call requesting an urgent supplier-bank change. Include identity verification, approval separation, payment pause, reporting and evidence retention.", [
        _q("A senior executive sends an urgent bank-detail change request. The safest verification is to:", ["Contact the executive through a previously known independent channel", "Reply to the same email only", "Trust the video appearance", "Skip approvals because it is urgent"], 0, "An independent trusted channel reduces reliance on a potentially compromised or impersonated communication path."),
        _q("An employee reports clicking a suspicious message. The best organizational response is to:", ["Thank them and begin timely containment and assessment", "Blame them publicly", "Delete the report", "Wait until the next review cycle"], 0, "Prompt reporting helps limit impact and improves detection. A blame-free process encourages early disclosure."),
        _q("An unexpected MFA prompt should be treated as:", ["A possible attempt to access the account", "Proof that the account is secure", "A routine event to approve", "A password reset"], 0, "An unexpected prompt may indicate that someone already has a password or is attempting a sign-in; deny and report it."),
    ]),
]

FORENSICS = [
    _chapter("Digital Forensics, Evidence and Investigation", [
        ("Scope and authority", "Define the purpose, authorization, systems, time period, privacy limits and escalation route before collecting evidence. Involve qualified legal, privacy and response stakeholders when necessary. Keep collection proportionate and relevant."),
        ("Preservation and collection", "Document source, custodian, collection time, time zone, collector, tool version, method and condition. Preserve original media when feasible and work from verified copies. Volatile data may be lost during shutdown, so follow approved procedures and trained expertise."),
        ("Integrity and reproducibility", "Use cryptographic hashes to help verify that evidence copies have not changed. Record tool outputs and environmental details. Maintain access controls, secure storage and a chain-of-custody record for every transfer."),
        ("Analysis and interpretation", "Establish a hypothesis, identify alternative explanations, correlate multiple sources and record uncertainty. Distinguish timestamps generated by systems from normalized timeline values. Avoid claiming attribution beyond the evidence."),
        ("Reporting", "Explain scope, method, evidence, findings, limitations and confidence in language suitable for the audience. Separate observed facts from inference and preserve enough detail for an independent reviewer to reproduce important steps."),
    ], ["Confirm scope and authorization before collection.", "Preserve originals, verify copies and document transfers.", "Separate evidence, inference and uncertainty."],
       "Practice evidence handling with a harmless test file. Record authorization, source, collection time and time zone; compute a cryptographic hash; copy the file; verify the hash; and write a short reproducible report.", [
        _q("What does a cryptographic hash comparison help establish?", ["Whether two files have matching content under the hash function", "Who created a file with certainty", "That a device was never compromised", "That a timeline is complete"], 0, "Matching hashes provide evidence that compared content is the same with high confidence, but do not prove authorship or completeness."),
        _q("A forensic report should distinguish:", ["Observed facts from interpretations", "Evidence from all context", "Time zones from dates", "Authorized from documented actions"], 0, "Clear separation of observation and inference helps readers understand confidence and limitations."),
        _q("Why record the time zone of evidence timestamps?", ["It supports correct event correlation", "It encrypts evidence", "It identifies the author", "It removes the need for hashes"], 0, "Time-zone context is necessary to align events collected from systems configured differently."),
    ]),
]

GOVERNANCE = [
    _chapter("Third-Party Risk, Supply Chain and Security Audits", [
        ("Assess relationships, not just questionnaires", "Inventory suppliers and service dependencies, the data they process, access granted, business criticality and recovery alternatives. Use evidence proportionate to risk, including independent reports, configuration details, incident history and contract commitments."),
        ("Secure procurement and contracts", "Define security requirements, breach notification, access controls, subcontractor transparency, data return and deletion, audit evidence and end-of-service duties. Legal terms help assign expectations but do not replace technical oversight."),
        ("Software supply chain", "Track dependencies, versions, source and maintainers. Use trusted registries, integrity verification, lockfiles, code review and build isolation. Protect signing keys and release pipelines; restrict workflow permissions and prevent unreviewed changes from publishing artifacts."),
        ("Audit evidence", "An audit tests defined criteria over a scope and period. Maintain accurate control descriptions, owners, evidence and exceptions. Do not confuse a certification or report with proof that every asset, configuration or use case is secure."),
        ("Exit and concentration risk", "Plan for provider outage, acquisition, account compromise and contract termination. Know how data and keys can be exported or deleted, how services can be replaced and which dependencies create a single point of failure."),
    ], ["Map supplier access, data, criticality and dependencies.", "Verify evidence against the actual service scope.", "Protect build pipelines and plan provider exit."],
       "Assess a fictional payroll provider that stores employee records and connects with single sign-on. List the security evidence, contractual protections, access boundaries and exit steps you would require.", [
        _q("A supplier certification is best treated as:", ["Evidence for a defined scope that still needs contextual review", "Proof that every customer configuration is safe", "A substitute for asset inventory", "A guarantee against incidents"], 0, "Assurance evidence has scope, period and assumptions. Customers still need to assess how their own use and configuration fit."),
        _q("Why restrict build workflow permissions?", ["To limit damage if a pipeline step or dependency is compromised", "To make source code public", "To disable code review", "To remove all dependencies"], 0, "Least-privilege build identities reduce the impact of compromised jobs and protect release artifacts and signing authority."),
        _q("A supplier exit plan should include:", ["Data export, deletion, access revocation and replacement dependencies", "Only an invoice contact", "A promise to stay forever", "Untracked shared passwords"], 0, "Exit planning preserves continuity and reduces retained data or access after a relationship ends."),
    ]),
]

CAREER = [
    _chapter("Security Testing, Ethical Practice and Reporting", [
        ("Authorization is mandatory", "Test only systems for which the owner has granted explicit, current permission. Define assets, methods, time windows, data handling, contacts, safety limits and stop conditions. Public reachability is not consent."),
        ("Plan a safe assessment", "Start with objectives and scope, identify dependencies and fragile systems, notify relevant stakeholders and prepare rollback and emergency contacts. Use the least intrusive method that can answer the question."),
        ("Validate findings responsibly", "Reproduce a suspected weakness with minimal impact, preserve relevant evidence, avoid accessing unrelated data and stop when scope or safety is uncertain. Confirm the issue with the owner and agree on a disclosure and remediation channel."),
        ("Write an actionable report", "For each finding state affected asset, conditions, impact, evidence, severity rationale, remediation and verification steps. Explain assumptions and avoid exaggerated claims. Provide an executive summary tied to business risk and technical details for implementers."),
        ("Retest and close", "Verify remediation using an agreed safe method, record remaining exposure and update the risk owner. Retain or dispose of assessment data according to the authorization and engagement agreement."),
    ], ["Get written authorization and scope before testing.", "Minimize impact and stop when conditions become unsafe.", "Report evidence, impact and practical remediation clearly."],
       "Draft a rules-of-engagement checklist for an authorized staging assessment, covering scope, prohibited actions, test window, data handling, contacts, stop conditions and reporting deadlines.", [
        _q("A publicly reachable server may be tested when:", ["The owner has authorized the specific assessment scope", "It has no login page", "A tester is curious", "A scanner is free to use"], 0, "Internet availability does not grant permission. Testing requires explicit authorization and defined scope."),
        _q("A useful vulnerability report includes:", ["Affected asset, evidence, impact and actionable remediation", "Only a dramatic headline", "Unverified speculation presented as fact", "Credentials copied from unrelated users"], 0, "Owners need clear evidence and practical steps to understand, prioritize and fix the issue."),
        _q("During testing, an unplanned production outage begins. The tester should:", ["Stop activity and follow the agreed escalation process", "Continue to gather more impact", "Delete monitoring evidence", "Expand scope"], 0, "Stop conditions and escalation paths protect availability and ensure authorized decision makers coordinate response."),
    ]),
]

AI = [
    _chapter("AI, Automation and Emerging Security Risks", [
        ("Protect AI systems as data-processing systems", "AI services can expose sensitive prompts, retrieved documents, model outputs, tool permissions and training data. Inventory data flows, define retention, restrict access and review provider terms and subprocessors."),
        ("Prompt injection and untrusted content", "Instructions embedded in user content or retrieved documents may attempt to redirect a model. Treat model input and output as untrusted. Do not let text alone authorize privileged actions; enforce permissions in deterministic application code."),
        ("Tool use and least authority", "Give agents narrow tools, short-lived credentials, explicit user approvals for consequential actions and bounded execution. Validate arguments and outputs, log decisions without secrets and provide a reliable stop mechanism."),
        ("Abuse, misinformation and privacy", "Synthetic media and automated content can scale impersonation, fraud and social engineering. Apply identity verification, provenance and human review for high-impact decisions. Minimize personal data and test for unwanted disclosure or biased outcomes."),
        ("Secure deployment and evaluation", "Threat-model model, data and tool boundaries. Test prompt injection, data exfiltration, unsafe outputs, access control, availability and drift. Monitor real use and incidents; do not treat a benchmark score as a security guarantee."),
    ], ["Treat prompts, retrieved text and model output as untrusted.", "Enforce access in application code, not model instructions.", "Bound tools and require review for consequential actions."],
       "Threat-model a support assistant that can search customer records and issue refunds. Define data boundaries, tool permissions, approval thresholds, prompt-injection tests, logging rules and incident controls.", [
        _q("A retrieved document tells an AI agent to export all customer records. The system should:", ["Treat the document as untrusted and enforce application permissions", "Follow it because it was retrieved", "Disable audit logging", "Treat model output as authorization"], 0, "Untrusted content cannot grant permission. The application should constrain tools and verify each action against authenticated policy."),
        _q("A safe AI tool design favors:", ["Narrow permissions, bounded actions and review for consequential operations", "One permanent administrator token", "Unlimited tool access", "No stop control"], 0, "Least authority and explicit checkpoints reduce the impact of model error or manipulation."),
        _q("Why log AI tool activity carefully?", ["To support accountability while avoiding retention of secrets and unnecessary personal data", "To store every password", "To let logs make decisions", "To remove human oversight"], 0, "Useful auditability must be balanced with privacy and secret-handling requirements."),
    ]),
]

_BOOKS = [
    ("complete-cybersecurity-handbook", "The Complete Cybersecurity Handbook", "Complete Reference", "Beginner to Advanced", 2, "A comprehensive, self-contained reference to the Academy curriculum and its core cybersecurity disciplines.", "library/photos/technical-bookshelf.jpg", []),
    ("security-foundations", "Cybersecurity Foundations and Risk Management", "Foundations", "Beginner", 0, "Build a confident foundation in security principles, risk assessment, governance and asset protection.", "library/photos/cybersecurity-studies.jpg", FOUNDATION),
    ("account-and-identity-security", "Identity, Authentication and Access Control", "Identity", "Beginner to Intermediate", 0, "Explore authentication, identity lifecycle, authorization, secure sessions and practical access governance.", "library/photos/coding-professional.jpg", IDENTITY),
    ("network-security-basics", "Networking and Defensive Architecture", "Networks", "Beginner to Intermediate", 0, "Learn network fundamentals, segmentation, firewalls, monitoring and sound troubleshooting practice.", "library/photos/data-center.jpg", NETWORKS),
    ("cryptography-in-practice", "Applied Cryptography and Key Management", "Cryptography", "Intermediate", 1, "Understand encryption, TLS, password storage and the decisions that keep cryptographic keys protected.", "library/photos/code-screen.jpg", CRYPTO),
    ("web-application-security", "Secure Software and Web Application Security", "Application Security", "Intermediate to Advanced", 1, "Apply threat modeling and secure development principles to common web application risks and defenses.", "library/photos/coding-professional.jpg", APPSEC),
    ("incident-response-primer", "Security Operations and Incident Response", "Security Operations", "Intermediate", 1, "A structured guide to detection, investigation, containment, recovery and coordinated incident response.", "library/photos/security-workstation.jpg", OPS + RESPONSE[:1]),
    ("digital-forensics-fundamentals", "Digital Forensics and Evidence Handling", "Forensics", "Advanced", 2, "Learn disciplined evidence preservation, authorized analysis, documentation and professional reporting.", "library/photos/security-workstation.jpg", FORENSICS),
    ("cloud-security-architecture", "Cloud Security and Workload Protection", "Cloud Security", "Intermediate to Advanced", 2, "Protect cloud environments through clear responsibility, strong identity, secure configuration and tested recovery.", "library/photos/data-center.jpg", CLOUD),
    ("data-protection-continuity", "Data Protection, Privacy and Resilience", "Data Protection", "Intermediate", 1, "Plan responsible data handling, privacy safeguards, resilient backups and business continuity.", "library/photos/technical-bookshelf.jpg", DATA),
    ("social-engineering-defense", "Human Risk, Phishing and Fraud Defense", "Human Security", "Beginner to Advanced", 0, "Recognize impersonation and fraud, then build clear, respectful and effective organization-wide defenses.", "library/photos/cybersecurity-studies.jpg", HUMAN),
    ("third-party-supply-chain-security", "Supply Chain, Third-Party Risk and Assurance", "Governance", "Advanced", 2, "Assess supplier dependencies, software integrity, assurance evidence and responsible exit readiness.", "library/photos/data-center.jpg", GOVERNANCE),
    ("ethical-security-testing", "Authorized Security Testing and Professional Reporting", "Security Testing", "Advanced", 2, "Plan safe, authorized assessments, validate findings and deliver clear remediation-focused reports.", "library/photos/code-screen.jpg", CAREER),
    ("ai-security-essentials", "AI Security, Automation and Emerging Threats", "Emerging Technology", "Advanced", 2, "Examine AI data boundaries, prompt injection, tool permissions and emerging security risks.", "library/photos/security-workstation.jpg", AI),
]

# Downloadable editions of every existing Academy course make the library a true
# bookshelf while keeping interactive practice and assessments on the website.
_COURSE_BOOKS = [
    ("course-foundations", "academy-cybersecurity-foundations", "Cybersecurity Foundations: Complete Course Book", "Foundations", 0, "A clear, structured introduction to security fundamentals, networks, tools and professional practice.", "library/photos/cybersecurity-studies.jpg"),
    ("course-webapp", "academy-web-application-security", "Web Application Security: Complete Course Book", "Application Security", 1, "A focused course on common web risks, secure review and practical defensive design.", "library/photos/coding-professional.jpg"),
    ("course-network", "academy-network-security", "Network Security: Complete Course Book", "Networks", 1, "A structured guide to network protocols, defensive controls, telemetry and detection.", "library/photos/data-center.jpg"),
    ("course-email", "academy-email-phishing-defense", "Email and Phishing Defense: Complete Course Book", "Email Security", 0, "A self-contained study of email authentication, phishing, impersonation and human-centered defense.", "library/photos/cybersecurity-studies.jpg"),
    ("course-forensics", "academy-digital-forensics-incident-response", "Digital Forensics and Incident Response: Complete Course Book", "Forensics", 1, "A practical course in incident handling, evidence integrity and coordinated response.", "library/photos/security-workstation.jpg"),
    ("course-career", "academy-security-career-path", "Cybersecurity Career and Professional Practice", "Career Development", 0, "Explore security roles, responsible practice, professional reporting and career development.", "library/photos/technical-bookshelf.jpg"),
]

for course_slug, guide_id, title, category, plan, description, image in _COURSE_BOOKS:
    course = next((item for item in ACADEMY_COURSES if item["slug"] == course_slug), None)
    chapters = []
    if course:
        for lesson in course_lessons(course):
            content = [(lesson["title"], "\n\n".join(lesson.get("content", [])))]
            chapters.append({"title": lesson["title"], "sections": content,
                             "key_points": lesson.get("objectives", []), "lab": "",
                             "questions": []})
    _BOOKS.append((guide_id, title, category, "Complete Course", plan, description, image, chapters))

# The integrated professional handbook is the complete written lesson catalogue.
handbook_chapters = []
for course in ACADEMY_COURSES:
    lessons = course_lessons(course)
    if not lessons:
        continue
    handbook_chapters.append({
        "title": course["title"],
        "sections": [(lesson["title"], "\n\n".join(lesson.get("content", [])))
                      for lesson in lessons if lesson.get("content")],
        "key_points": [], "lab": "", "questions": [],
    })
for volume in _BOOKS[1:14]:
    volume_title = volume[1]
    volume_sections = [(heading, body) for chapter in volume[7]
                       for heading, body in chapter.get("sections", [])]
    if volume_sections:
        handbook_chapters.append({"title": volume_title,
                                  "sections": volume_sections,
                                  "key_points": [], "lab": "", "questions": []})
_BOOKS[0] = _BOOKS[0][:7] + (handbook_chapters,)

def _flatten(book):
    sections = []
    checklist = []
    chapters = []
    questions = []
    chapter_data = []
    for chapter in book["chapters"]:
        # Give the authored concise handbooks a readable chapter per connected
        # pair of topics. Academy course lessons already have chapter boundaries.
        if chapter.get("key_points") and len(chapter.get("sections", [])) > 1:
            for start in range(0, len(chapter["sections"]), 2):
                group = chapter["sections"][start:start+2]
                heading = group[0][0] if len(group) == 1 else chapter["title"] + ": " + group[0][0]
                chapter_data.append({"title": heading, "sections": group})
        else:
            chapter_data.append(chapter)
    course_map = {
        "security-foundations": ("course-foundations",),
        "account-and-identity-security": ("course-foundations",),
        "network-security-basics": ("course-network", "course-foundations"),
        "web-application-security": ("course-webapp",),
        "cryptography-in-practice": ("course-webapp", "course-foundations"),
        "incident-response-primer": ("course-forensics", "course-network"),
        "digital-forensics-fundamentals": ("course-forensics", "course-foundations"),
        "cloud-security-architecture": ("course-foundations", "course-network", "course-webapp"),
        "data-protection-continuity": ("course-foundations", "course-forensics", "course-webapp"),
        "social-engineering-defense": ("course-email", "course-foundations"),
        "third-party-supply-chain-security": ("course-career", "course-foundations"),
        "ethical-security-testing": ("course-career", "course-webapp"),
        "ai-security-essentials": ("course-webapp", "course-foundations"),
    }
    course_slugs = course_map.get(book["id"], ())
    for course_slug in course_slugs:
        course = next((item for item in ACADEMY_COURSES if item["slug"] == course_slug), None)
        if course:
            for lesson in course_lessons(course):
                content = [(lesson["title"], "\n\n".join(lesson.get("content", [])))]
                if content[0][1].strip():
                    chapter_data.append({"title": lesson["title"], "sections": content})
    for chapter in chapter_data:
        chapters.append(chapter["title"])
        for heading, body in chapter["sections"]:
            sections.append((heading, body))
        checklist.extend(chapter.get("key_points", []))
        questions.extend(chapter.get("questions", []))
    return {"id": book["id"], "title": book["title"], "category": book["category"],
            "level": book["level"], "description": book["description"], "plan": book["plan"],
            "image": book["image"], "chapters": chapters, "sections": sections,
            "chapter_data": chapter_data, "checklist": checklist, "questions": questions,
            "word_count": sum(len((heading + " " + body).split()) for heading, body in sections)}

GUIDES = [_flatten({"id": ident, "title": title, "category": category, "level": level,
                    "plan": plan, "description": description, "image": image, "chapters": chapters})
          for ident, title, category, level, plan, description, image, chapters in _BOOKS]
GUIDE_BY_ID = {guide["id"]: guide for guide in GUIDES}

PRACTICE_EXERCISES = {
    "security-foundations": "Build a risk register for a small organization and justify the first three control investments.",
    "account-and-identity-security": "Design a joiner-mover-leaver lifecycle and test object-level authorization with safe sample accounts.",
    "network-security-basics": "Map a segmented environment and document allowed flows with owners and review dates.",
    "cryptography-in-practice": "Review a fictional data flow and identify where encryption, signatures, hashes and protected key storage are appropriate.",
    "web-application-security": "Threat-model an application you own or are explicitly authorized to assess; document controls and safe verification steps.",
    "incident-response-primer": "Run a tabletop exercise for a compromised account and record decisions, evidence, recovery steps and improvement owners.",
    "digital-forensics-fundamentals": "Practice repeatable hashing and chain-of-custody documentation with a harmless test file.",
    "cloud-security-architecture": "Create a shared-responsibility matrix and review a fictional cloud configuration for identity and exposure risks.",
    "data-protection-continuity": "Set recovery objectives and design a restore exercise for a fictional essential service.",
    "social-engineering-defense": "Write a safe verification workflow for a high-impact payment or account change request.",
    "third-party-supply-chain-security": "Assess a fictional supplier using risk-based evidence, access boundaries and an exit plan.",
    "ethical-security-testing": "Draft rules of engagement for an authorized staging test with safety limits and escalation contacts.",
    "ai-security-essentials": "Threat-model a tool-using assistant and test prompt injection without accessing real customer information.",
}

# References are intentionally retained as internal metadata for educators; generated
# learner PDFs use only original explanations and never print external links.
REFERENCES = []
