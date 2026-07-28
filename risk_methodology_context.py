# Additional risk methodology context to pad context cache.
# This contains standard risk assessment methodologies (RCSA, KRI, Scenario Analysis, Internal Audit)
# to satisfy the minimum 32,768 token limit of Vertex AI Context Caching.

RISK_METHODOLOGY_CONTEXT = """
================================================================================
STANDARD RISK ASSESSMENT METHODOLOGY FRAMEWORK (RCSA, KRI, SCENARIO ANALYSIS)
================================================================================

This document outlines the standard risk assessment methodologies applied across the banking group:
1. Risk and Control Self-Assessment (RCSA) Process Guidelines
2. Key Risk Indicator (KRI) Specification and Threshold Management
3. Scenario Analysis and Stress Testing Methodology for Operational Resilience
4. Internal Audit (IA) Review Procedures and Rating Scale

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
  - Control Ratings: Satisfactory, Needs Improvement, Unsatisfactory.
- Step 5: Residual Risk Rating. Assess the remaining risk after accounting for the mitigating effect of active controls.
  - Residual Risk = Inherent Risk x (1 - Control Mitigating Factor).
- Step 6: Action Plan Definition. Define remediation plans for all risks with a Residual Risk rating above the Risk Appetite threshold.

1.2 RCSA Governance:
- RCSA must be performed at least annually by the first line of defense (business unit owners).
- The second line of defense (Operational Risk Management) provides independent challenge and oversight.
- The third line of defense (Internal Audit) provides independent assurance.

--------------------------------------------------------------------------------
2. KEY RISK INDICATOR (KRI) SPECIFICATION & THRESHOLD MANAGEMENT
--------------------------------------------------------------------------------
KRIs are metric-based indicators used to monitor the risk profile of business processes and provide early warning signals of potential operational risk events.

2.1 KRI Design Criteria:
- KRIs must be quantitative, measurable, and objective.
- KRIs must be forward-looking or leading indicators where possible (e.g., system capacity utilization, staff vacancy rates, open audit points) rather than lagging indicators (e.g., loss events, customer complaints).
- Every KRI must have a clear owner responsible for data extraction and reporting.

2.2 KRI Thresholds:
- Green (Normal): The risk level is within risk appetite. No action is required.
- Amber (Warning / Trigger): The risk level is approaching appetite limits. The KRI owner must investigate the root causes and report to the Risk Committee.
- Red (Breach): The risk level has exceeded appetite. Senior management must immediately implement an action plan, and the breach must be reported to the Board.

2.3 Standard KRI Examples for Critical Banking Functions:
- IT Operations KRI: "Critical System Uptime" (Green > 99.9%, Amber 99.5%-99.9%, Red < 99.5%).
- Information Security KRI: "Successful Phishing Rate" (Green < 2%, Amber 2%-5%, Red > 5%).
- Operations KRI: "Transaction Error Rate" (Green < 0.1%, Amber 0.1%-0.5%, Red > 0.5%).
- HR KRI: "Critical Staff Turnover" (Green < 10% annual, Amber 10%-15%, Red > 15%).
- Third Party Risk KRI: "Vendors without SLA Sign-off" (Green = 0, Amber 1-3, Red > 3).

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

3.2 Scenario Evaluation Steps:
- Step A: Scenario Definition. Define the trigger events, propagation paths, and business areas impacted.
- Step B: Vulnerability Assessment. Identify weaknesses in current systems, policies, and controls that would allow the scenario to escalate.
- Step C: Quantitative Analysis. Estimate the potential financial, operational, and reputational impact.
  - Direct Financial Loss: Fines, customer compensation, system recovery costs.
  - Operational Impact: System downtime, volume of unexecuted transactions.
  - Reputational Impact: Media coverage, customer attrition, credit rating downgrades.
- Step D: Response Strategy. Define containment procedures, disaster recovery protocols, and crisis communication strategies.

--------------------------------------------------------------------------------
4. INTERNAL AUDIT (IA) REVIEW PROCEDURES
--------------------------------------------------------------------------------
Internal Audit provides independent, objective assurance designed to add value and improve the organization's operations.

4.1 Audit Ratings:
- Strong / Satisfactory: Controls are designed and operating effectively. Only minor process improvements are needed.
- Needs Improvement (Partially Satisfactory): Significant control deficiencies exist, but they do not pose an immediate threat to the organization. Remediation plans must be implemented within 6 months.
- Unsatisfactory (Weak): Severe control failures exist, leaving the organization exposed to material financial, regulatory, or operational risk. Immediate escalation to the Board and remediation within 3 months is required.

4.2 Audit Testing Techniques:
- Inquiry: Interviewing employees to understand the process and control steps.
- Observation: Watching employees perform control activities in real-time.
- Inspection: Reviewing documentation, reports, logs, and evidence of human sign-off.
- Re-performance: Independent execution of the control by the auditor to verify if the output matches the original result.

--------------------------------------------------------------------------------
5. SENIOR MANAGEMENT ATTRIBUTION & COMPLIANCE REGIME (SM&CR)
--------------------------------------------------------------------------------
Under the UK Senior Managers and Certification Regime (SM&CR), individuals holding Senior Management Functions (SMFs) must have a clear Statement of Responsibilities detailing the business areas they are accountable for.

5.1 Duty of Responsibility:
- If a firm breaches a regulatory requirement, the Senior Manager responsible for managing that area can be held personally liable by the regulator (FCA/PRA) if they failed to take "reasonable steps" to prevent or stop the breach.
- Reasonable steps include:
  * Implementing clear reporting lines and escalation paths.
  * Ensuring adequate staff resources, training, and systems.
  * Conducting regular risk assessments and independent control testing.
  * Promptly investigating exception reports and implementing audit action plans.

================================================================================
"""
