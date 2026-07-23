# Additional banking standards and compliance testing data to pad context cache.
# This contains standard operational security controls, audit logs, and vendor matrices
# to ensure we exceed the 32,768 token limit of Vertex AI Context Caching.

BANKING_STANDARDS_CONTEXT = """
================================================================================
SUPPLEMENTAL BANKING COMPLIANCE & CONTROLS SPECIFICATIONS
================================================================================

This document contains standard operational risk matrices, sample control logs, and testing procedures:
1. Vendor Due Diligence Questionnaire (Standard TPRM Questionnaire)
2. Sample Information Security incident Checklist
3. KYC Verification Checklist for High-Risk Customers
4. Transaction Monitoring Flag Logic and disposition rules

--------------------------------------------------------------------------------
1. VENDOR DUE DILIGENCE QUESTIONNAIRE (TPRM-Q)
--------------------------------------------------------------------------------
Financial entities must evaluate the security posture of all third-party vendors. The following standard questionnaire must be completed before entering into any contract:

Section 1: Information Security & Data Protection
- Q1.1: Do you have a certified ISO/IEC 27001 Information Security Management System (ISMS)? (Y/N - Provide certificate)
- Q1.2: Do you maintain a formal Data Protection Policy in compliance with GDPR? (Y/N)
- Q1.3: Is all customer data encrypted both in transit (using TLS 1.3) and at rest (using AES-256)? (Y/N)
- Q1.4: Do you conduct annual external penetration testing? (Y/N - Provide executive summary of the latest report)
- Q1.5: Do you have a formal process to manage, classify, and report data breaches within 72 hours? (Y/N)

Section 2: Operational Resilience & Disaster Recovery
- Q2.1: Do you have a documented Business Continuity Plan (BCP) and Disaster Recovery Plan (DRP)? (Y/N)
- Q2.2: How often do you test your DRP? (Annually/Bi-annually/Other - Provide testing records)
- Q2.3: What is your Recovery Time Objective (RTO) and Recovery Point Objective (RPO) for the service being provided?
- Q2.4: Do you host systems in redundant, geographically separated data centers? (Y/N)
- Q2.5: Do you have exit plans allowing the organization to retrieve its data and migrate services in the event of your insolvency? (Y/N)

Section 3: Model Risk & AI Governance (if supplying AI/algorithmic systems)
- Q3.1: Do you provide detailed mathematical descriptions and validation reports for your models? (Y/N)
- Q3.2: Do you regularly monitor your algorithms for bias and drift? (Y/N - Detail the methodology)
- Q3.3: Does your system support human override and the setting of risk limits? (Y/N)

--------------------------------------------------------------------------------
2. SAMPLE INFORMATION SECURITY INCIDENT CHECKLIST
--------------------------------------------------------------------------------
In the event of an information security incident, the Security Operations Center (SOC) must execute the following checklist immediately:

- [ ] Identify and Containment:
  - Identify the source of the compromise (IP address, user account, compromised system).
  - Terminate compromised user sessions and isolate affected servers from the network.
  - Revoke affected security keys and force password resets.
- [ ] Classification:
  - Estimate the scope of compromised data (Personal Data, Proprietary Data, System Logs).
  - Determine if the incident meets the criteria of a "Major Incident" under DORA.
- [ ] Investigation:
  - Extract and preserve forensic logs (CCTV, firewall logs, active directory logs, application logs).
  - Perform malware analysis and identify vulnerability exploits.
- [ ] Notification:
  - If personal data is compromised, notify the Data Protection Officer (DPO) immediately to evaluate GDPR 72-hour reporting.
  - If a major ICT incident under DORA is confirmed, notify the risk committee to prepare the 24-hour regulatory notification.
- [ ] Remediation:
  - Apply security patches, restore systems from clean backups, and verify system integrity.
  - Conduct a post-incident review to document lessons learned and update the risk register.

--------------------------------------------------------------------------------
3. KYC VERIFICATION CHECKLIST (HIGH-RISK CUSTOMERS)
--------------------------------------------------------------------------------
High-risk customers (e.g., Politically Exposed Persons - PEPs, customers from high-risk third countries) are subject to Enhanced Due Diligence (EDD):

- [ ] Verify Source of Wealth (SOW):
  - Obtain tax returns, bank statements, audited corporate accounts, or legal documents proving how the customer's total wealth was accumulated.
- [ ] Verify Source of Funds (SOF):
  - Document the origin of the funds used in the transactions (e.g., salary, inheritance, property sale).
- [ ] Identify Beneficial Ownership:
  - Map the complete corporate structure.
  - Identify all Ultimate Beneficial Owners (UBOs) holding more than 10% of shares or voting rights.
  - Verify UBO identities using government-issued photo documents.
- [ ] Sanctions Screening:
  - Screen all UBOs and directors against EU, UK, UN, and US sanctions lists.
  - Screening must be performed daily on an automated basis.
- [ ] Board Approval:
  - Establishing a relationship with a PEP or high-risk customer requires formal approval from the AML Director or Chief Risk Officer (CRO).

--------------------------------------------------------------------------------
4. TRANSACTION MONITORING FLAG LOGIC
--------------------------------------------------------------------------------
Transaction monitoring systems apply quantitative rules to detect potential money laundering or terrorist financing activities:

Rule 1: Rapid Movement of Funds
- Trigger: A customer account receives a transfer exceeding $10,000 and immediately transfers more than 90% of the funds out of the account within 24 hours.
- Action: Flag for review. The AML analyst must check the commercial rationale for the transactions.

Rule 2: Structuring / Smurfing
- Trigger: Multiple cash deposits or transfers under the reporting threshold (e.g., $9,500 deposits) occurring within a 7-day window, total exceeding $30,000.
- Action: Flag for review. AML analyst must check if the transactions are designed to evade the cash transaction reporting limit.

Rule 3: Inactive Account Reactivation
- Trigger: An account that has been dormant for over 180 days suddenly receives a transaction exceeding $20,000.
- Action: Temporary account hold. Verify client identity and source of funds before releasing.

Rule 4: High-Risk Country Transactions
- Trigger: Any transfer to or from an account located in a country blacklisted by the Financial Action Task Force (FATF).
- Action: Automated block and mandatory filing of a Suspicious Activity Report (SAR).

================================================================================
"""
