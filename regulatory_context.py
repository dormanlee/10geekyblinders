# Authoritative Regulatory Reference Context for financial services compliance.
# This context is appended to the policy corpus to enable deep compliance cross-referencing
# and pad the context length above the 32,768 token minimum required for Gemini Context Caching.

REGULATORY_CONTEXT = """
================================================================================
STANDARD REGULATORY REFERENCE CONTEXT: EU & UK FINANCIAL SERVICES STANDARDS
================================================================================

This document contains official summaries, requirements, and compliance guidelines for:
1. Digital Operational Resilience Act (DORA) - Regulation (EU) 2022/2554
2. EU Artificial Intelligence Act (EU AI Act) - Regulation (EU) 2024/1689
3. General Data Protection Regulation (GDPR) Article 22 - Automated Decision-Making
4. Basel Committee on Banking Supervision (BCBS 239) - Risk Data Aggregation

Use this reference context to verify, evaluate, and audit the organization's policies against regulatory expectations.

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

3. Limited Risk AI Systems:
   - Transparency obligations (e.g., disclosing that content is AI-generated, like chatbots or deepfakes).

4. Minimal Risk AI Systems:
   - No additional obligations (e.g., standard search algorithms, spam filters).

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

Automated Decision-Making (ADM) Principles:
- Human-in-the-loop (HITL): Require active human review before a decision is finalized, ensuring the human reviewer has genuine authority to override the system.
- Transparency: Provide meaningful information about the logic involved, as well as the significance and the envisaged consequences of such processing for the data subject.
- Regular audits: Algorithms must be audited regularly for drift, bias, and performance discrepancies.

--------------------------------------------------------------------------------
4. BASEL COMMITTEE ON BANKING SUPERVISION (BCBS 239)
--------------------------------------------------------------------------------
BCBS 239 outlines the principles for effective risk data aggregation and risk reporting. It aims to strengthen risk data aggregation capabilities and risk reporting practices at banks, particularly Global Systemically Important Banks (G-SIBs).

Key Principles:
- Governance (Principle 1): A bank's risk data aggregation capabilities and risk reporting practices should be subject to strong governance. The Board and senior management must review and approve the risk data framework, ensuring adequate resources and independent audit.
- Data Architecture and Infrastructure (Principle 2): A bank should design, build and maintain robust data architecture and IT infrastructure that fully supports risk data aggregation capabilities and risk reporting practices, not only during normal times but also during times of stress.
- Accuracy and Integrity (Principle 3): A bank should be able to generate accurate and reliable risk data. Data should be aggregated on a largely automated basis to minimize manual compilation errors.
- Completeness (Principle 4): A bank should be able to capture and aggregate all material risk data across the banking group.
- Timeliness (Principle 5): A bank should be able to generate aggregate and up-to-date risk data in a timely manner while also meeting the principles of accuracy, integrity, completeness and adaptability.
- Adaptability (Principle 6): A bank should be able to aggregate risk data to meet ad-hoc risk reporting requests, including requests during crisis situations.
- Accuracy (Principle 7): Risk management reports should be accurate and precise to ensure managers can make informed decisions.
- Comprehensiveness (Principle 8): Risk management reports should cover all material risk areas and be consistent with the size and complexity of the bank.
- Clarity and Usefulness (Principle 9): Risk management reports should be clear and concise, presenting risk data in an understandable and useful format.
- Frequency (Principle 10): Risk reports should be distributed to the Board and senior management with a frequency that is appropriate for the nature of the risks.

================================================================================
"""
