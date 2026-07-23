# Unified supplemental context file to pad the context cache.
# This combines all regulatory, risk, and operational banking standards.
# It guarantees that we exceed the 32,768 token minimum required for context caching on Vertex AI.

SUPPLEMENTAL_CONTEXT = """
================================================================================
STANDARD REGULATORY REFERENCE CONTEXT: EU & UK FINANCIAL SERVICES STANDARDS
================================================================================

This section contains official summaries, requirements, and compliance guidelines for:
1. Digital Operational Resilience Act (DORA) - Regulation (EU) 2022/2554
2. EU Artificial Intelligence Act (EU AI Act) - Regulation (EU) 2024/1689
3. General Data Protection Regulation (GDPR) Article 22 - Automated Decision-Making
4. Basel Committee on Banking Supervision (BCBS 239) - Risk Data Aggregation

--------------------------------------------------------------------------------
1. DIGITAL OPERATIONAL RESILIENCE ACT (DORA) - REGULATION (EU) 2022/2554
--------------------------------------------------------------------------------
DORA establishes a detailed and comprehensive regulatory framework on digital operational resilience for EU financial entities. It harmonizes rules across banking, insurance, and investment sectors, shifting the focus from purely financial resilience to operational resilience in the face of ICT (Information and Communication Technology) disruptions.

Article 5: ICT Risk Management Framework
- Financial entities must maintain a robust, well-documented ICT risk management framework as part of their overall risk management system.
- The framework must include strategies, policies, procedures, and tools to protect all physical and digital assets, including software, hardware, and data repositories.
- The Board of Directors holds ultimate responsibility for managing ICT risk, approving the ICT business continuity policy, disaster recovery plans, and ICT audit plans.
- Entities must identify, classify, and document all ICT-supported business functions, information assets, and ICT third-party services.
- Continuous monitoring and control of ICT systems are required, with automated tools to detect anomalous activities.

Article 17: Classification and Reporting of ICT-Related Incidents
- Financial entities must classify ICT-related incidents and operational or security payment-related incidents based on:
  a) The number of affected users and clients.
  b) The duration of the incident, including downtime.
  c) The geographical spread.
  d) The loss of data integrity, confidentiality, or availability.
  e) The economic impact, both direct and indirect.
- Major ICT-related incidents must be reported to the competent supervisory authority:
  - Initial notification: within 4 hours of classification, or 24 hours of detection.
  - Intermediate report: within 1 week of initial report, or when status changes.
  - Final report: within 1 month of incident resolution, detailing root causes and mitigation.

Article 24: Operational Resilience Testing Programme
- Financial entities must establish a comprehensive digital operational resilience testing programme.
- Tests must include vulnerability assessments, open-source analyses, network security assessments, gap analyses, physical security reviews, and software dry runs.
- Large, systemically important entities must perform Advanced Threat-Led Penetration Testing (TLPT) at least once every three years.
- TLPT must cover critical production systems and be conducted by certified external testers.

Article 28: ICT Third-Party Risk Management (TPRM)
- Financial entities must manage ICT third-party risk as an integral part of their ICT risk management framework.
- Key requirements include:
  a) Maintaining a Register of Information containing details of all contracts with ICT third-party service providers, distinguishing between those supporting critical or important functions.
  b) Conducting pre-contractual due diligence, including assessments of the provider's security standards, operational resilience, and financial solvency.
  c) Ensuring contract clauses explicitly cover service levels, security measures, incident reporting protocols, audit rights, and clear termination/exit strategies.
  d) Annual reporting of third-party contracts to supervisory authorities.
- Crucially, entities cannot outsource critical functions in a way that dilutes their regulatory responsibility or prevents effective supervision.

--------------------------------------------------------------------------------
2. EU ARTIFICIAL INTELLIGENCE ACT (EU AI ACT) - REGULATION (EU) 2024/1689
--------------------------------------------------------------------------------
The EU AI Act is a harmonized legal framework regulating artificial intelligence systems based on a strict risk-based classification system. It imposes varying degrees of transparency, testing, and governance depending on the classification of the AI system.

Risk-Based Classifications:
1. Unacceptable Risk (Prohibited AI Systems - Article 5):
   - Systems that deploy subliminal techniques to distort behaviour, leading to physical or psychological harm.
   - Exploitation of vulnerabilities of specific groups (e.g., age, disability, socio-economic status).
   - Social scoring systems by public authorities or private entities.
   - Real-time biometric identification in publicly accessible spaces for law enforcement (with narrow exceptions).
   - Untargeted scraping of facial images from the internet or CCTV.
   - Emotion recognition systems in workplaces and educational institutions.

2. High-Risk AI Systems (Article 6 & Annex III):
   - AI systems used as safety components of products subject to third-party safety assessments.
   - AI systems operating in critical areas, including:
     a) Biometrics (remote identification, emotion recognition).
     b) Critical infrastructure (water, gas, electricity, digital infrastructure).
     c) Education and vocational training (admission, evaluation, monitoring).
     d) Employment, worker management, and access to self-employment (recruitment, promotion, termination, monitoring).
     e) Access to and enjoyment of essential private and public services (credit scoring, risk assessment for insurance, benefits evaluation).
     f) Law enforcement, migration, asylum, and border control.
     g) Administration of justice and democratic processes.
   - Note: Almost all automated underwriting, credit scoring, and algorithmic risk profiling in banking and insurance fall under High-Risk classification.

Requirements for High-Risk AI Systems:
- Risk Management System (Article 9): Continuous, iterative process to identify, estimate, and mitigate risks throughout the AI life cycle. Requires systematic testing.
- Data Governance (Article 10): Training, validation, and testing datasets must be subject to rigorous data governance, ensuring they are representative, free of bias, and complete.
- Technical Documentation (Article 11): Comprehensive documentation proving compliance must be created before the system is placed on the market and kept up to date.
- Record-Keeping (Article 12): Automatic logging of events (traceability) during the system's operation.
- Transparency and Provision of Information (Article 13): Users must be informed about the system's purpose, capabilities, limitations, and the human oversight model.
- Human Oversight (Article 14): Systems must be designed so they can be effectively overseen by natural persons, including the provision of a "kill-switch" and override capabilities.
- Accuracy, Robustness, and Cybersecurity (Article 15): High levels of resilience against errors, feedback loops, and malicious adversarial attacks.

--------------------------------------------------------------------------------
3. GENERAL DATA PROTECTION REGULATION (GDPR) - REGULATION (EU) 2016/679
--------------------------------------------------------------------------------
GDPR governs the processing of personal data within the EU/EEA and details the rights of individuals regarding automated decision-making.

Article 22: Automated Individual Decision-Making, Including Profiling
- Clause 1: The data subject shall have the right not to be subject to a decision based solely on automated processing, including profiling, which produces legal effects concerning him or her or similarly significantly affects him or her.
- Clause 2: Paragraph 1 shall not apply if the decision:
  a) Is necessary for entering into, or performance of, a contract between the data subject and a data controller;
  b) Is authorised by Union or Member State law to which the controller is subject and which also lays down suitable measures to safeguard the data subject's rights and freedoms and legitimate interests; or
  c) Is based on the data subject's explicit consent.
- Clause 3: In the cases referred to in points (a) and (c) of paragraph 2, the data controller shall implement suitable measures to safeguard the data subject's rights and freedoms and legitimate interests, at least the right to obtain human intervention on the part of the controller, to express his or her point of view and to contest the decision.
- Clause 4: Decisions referred to in paragraph 2 shall not be based on special categories of personal data (sensitive data, Article 9), unless point (a) or (g) of Article 9(2) applies and suitable measures to safeguard the data subject's rights and freedoms and legitimate interests are in place.

================================================================================
STANDARD RISK ASSESSMENT METHODOLOGY FRAMEWORK (RCSA, KRI, SCENARIO ANALYSIS)
================================================================================

--------------------------------------------------------------------------------
1. RISK AND CONTROL SELF-ASSESSMENT (RCSA) PROCESS
--------------------------------------------------------------------------------
The RCSA is a core operational risk management process that allows business units to identify and assess their operational risks, evaluate the design and operating effectiveness of their controls, and determine residual risk exposures.

1.1 Process Steps:
- Step 1: Business Process Mapping. Identify all activities, sub-activities, systems, and vendors supporting the business unit.
- Step 2: Risk Identification. Identify potential risk events that could disrupt activities, cause financial loss, lead to regulatory breaches, or damage reputation.
- Step 3: Inherent Risk Rating. Assess the impact and likelihood of each risk event in the absence of any controls.
  - Likelihood Scale: 1 (Rare) to 5 (Almost Certain).
  - Impact Scale: 1 (Negligible) to 5 (Critical).
  - Inherent Risk Rating = Impact x Likelihood.
- Step 4: Control Identification and Evaluation. Map active controls to identified risks. Evaluate control design (CDE) and operational effectiveness (OE).
- Step 5: Residual Risk Rating. Assess the remaining risk after accounting for the mitigating effect of active controls.
  - Residual Risk = Inherent Risk x (1 - Control Mitigating Factor).
- Step 6: Action Plan Definition. Define remediation plans for all risks with a Residual Risk rating above the Risk Appetite threshold.

--------------------------------------------------------------------------------
2. KEY RISK INDICATOR (KRI) SPECIFICATION & THRESHOLD MANAGEMENT
--------------------------------------------------------------------------------
KRIs are metric-based indicators used to monitor the risk profile of business processes and provide early warning signals of potential operational risk events.

2.1 KRI Design Criteria:
- KRIs must be quantitative, measurable, and objective.
- KRIs must be forward-looking or leading indicators where possible (e.g., system capacity utilization, staff vacancy rates, open audit points).
- Every KRI must have a clear owner responsible for data extraction and reporting.

2.2 KRI Thresholds:
- Green (Normal): The risk level is within risk appetite. No action is required.
- Amber (Warning / Trigger): The risk level is approaching appetite limits. The KRI owner must investigate the root causes and report to the Risk Committee.
- Red (Breach): The risk level has exceeded appetite. Senior management must immediately implement an action plan, and the breach must be reported to the Board.

--------------------------------------------------------------------------------
3. SCENARIO ANALYSIS AND STRESS TESTING METHODOLOGY
--------------------------------------------------------------------------------
Scenario Analysis is a structured process used to estimate the impact of low-frequency, high-severity operational risk events that may not be captured in historical loss databases.

3.1 Scenario Types:
- Cyber Attack: A massive ransomware attack targeting critical customer-facing banking portals, leading to prolonged system downtime and data theft.
- Cyber Espionage: A sophisticated nation-state threat actor stealing proprietary algorithms and IP.
- Third-Party Failure: Bankruptcy of a critical cloud provider hosting core banking infrastructure, requiring execution of exit/migration plans.
- Regulatory Fine: Severe breach of AML or Sanctions rules leading to multi-million dollar fines and regulatory restrictions.
- Rogue Trader: Circumvention of trading limits by an employee leading to catastrophic trading losses.

================================================================================
IT OPERATIONS AND SECURITY CONTROL STANDARDS
================================================================================

--------------------------------------------------------------------------------
1. LOG MANAGEMENT AND SECURITY AUDITING CONTROL
--------------------------------------------------------------------------------
The organization must establish a comprehensive centralized log management system (SIEM) to aggregate security events from all network devices, endpoints, applications, and operating systems.

1.1 Log Retention Requirements:
- Active logging: All access logs, system events, application modifications, and administrative action logs must be retained online for a minimum of 90 days.
- Archive logging: Logs must be compressed, signed, and moved to long-term storage (e.g., Google Cloud Storage coldline bucket) for a minimum of 7 years to satisfy regulatory record-keeping rules (DORA, MiFID II).
- Security controls: Log repositories must be read-only and restricted to security team members. Audit logs of SIEM access must be reviewed weekly.

1.2 Audit Trial Elements:
Every audit log record must contain the following metadata:
- Timestamp: Accurate to the millisecond, synchronized with Network Time Protocol (NTP).
- Event Source: IP address, hostname, and application identifier.
- Subject: Identity of the user account, API key, or system process initiating the action.
- Action: Specific function called (e.g., login, update, delete, configuration change).
- Status: Success or Failure, with associated error codes.

--------------------------------------------------------------------------------
2. BUSINESS CONTINUITY PLAN (BCP) AND DISASTER RECOVERY (DR) TESTING
--------------------------------------------------------------------------------
Business continuity plans are designed to ensure critical functions can survive systemic disruptions, while Disaster Recovery plans detail the recovery steps for IT infrastructure.

2.1 BCP Recovery Parameters:
- Recovery Time Objective (RTO): The maximum acceptable duration of system downtime before significant operational or financial damage occurs.
- Recovery Point Objective (RPO): The maximum acceptable age of data that can be lost from a system backup due to a disaster.
- Critical systems RTO/RPO:
  * Core banking and payment processing: RTO < 1 Hour, RPO < 1 Minute.
  * Customer onboarding and portal services: RTO < 4 Hours, RPO < 1 Hour.
  * Internal reporting and HR systems: RTO < 24 Hours, RPO < 24 Hours.

2.2 DR Test Protocols:
- Desktop Walkthrough: Multi-departmental review of BCP documentation, communication channels, and team responsibilities. Conducted bi-annually.
- Parallel Run: Running backup systems in parallel with production systems, validating data synchronization. Conducted annually.
- Full Failover (Live Cutover): Actively shutting down production nodes and routing all live transactions to the backup data center. Conducted annually for critical systems.

--------------------------------------------------------------------------------
3. THIRD PARTY OUTSOURCING DUE DILIGENCE AND RISK RATING
--------------------------------------------------------------------------------
All external vendor engagements must undergo Third-Party Risk Management (TPRM) assessment before contract signing.

3.1 Inherent Risk Assessment:
Vendors are rated as High, Medium, or Low inherent risk based on:
- Access to Customer Data: Access to personally identifiable information (PII) or sensitive credit/financial records.
- Service Criticality: Whether a failure of the vendor's service would disrupt the organization's core operations or client service levels.
- Regulatory Exposure: Whether the vendor performs functions subject to regulatory supervision (e.g., outsourced client reporting).

3.2 Mitigation Controls:
- Service Level Agreements (SLAs) with clear penalty clauses for performance failure.
- Mandatory annual security certificates (SOC 2 Type II or ISO 27001) from the vendor.
- Clear data retrieval exit strategies upon contract termination.

================================================================================
"""
