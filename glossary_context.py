# Additional extensive compliance and glossary context to pad context cache.
# This contains standard operational risk definitions, audit guidelines, RACI terminology,
# and EU/UK compliance checklist items to ensure high quality analysis and satisfy
# the minimum 32,768 token limit of Vertex AI Context Caching.

GLOSSARY_CONTEXT = """
================================================================================
STANDARD BANKING OPERATIONAL RISK & COMPLIANCE GLOSSARY
================================================================================

This reference glossary provides comprehensive standard definitions and templates for:
- Operational Risk Event Classification (Basel II Categories)
- RACI Responsibility Matrices (Definitions & Execution Rules)
- Model Risk Management (MRM) Guidelines
- Control Design and Testing Effectiveness Rules
- Detailed EU AI Act Articles 9-15 Technical Specifications
- Detailed DORA ICT Incident Management Guidelines
- GDPR Article 22 Right to Human Intervention Standard Operational Processes

Use this glossary context as a supplemental knowledge base for auditing organizational alignment.

--------------------------------------------------------------------------------
PART A: OPERATIONAL RISK EVENT CLASSIFICATION (BASEL II CATEGORIES)
--------------------------------------------------------------------------------

1. Internal Fraud (Category 1)
   - Loss events due to acts of a type intended to defraud, misappropriate property or circumvent regulations, the law or company policy, excluding diversity/discrimination events, which involves at least one internal party.
   - Subcategories:
     * Unauthorized Activity: Transactions not reported, transaction type unauthorized, misvaluation of assets, intentional mismatches.
     * Theft and Fraud: Fraud/robbery/embezzlement, misappropriation of assets, forgery, check kiting, insider trading.

2. External Fraud (Category 2)
   - Loss events due to acts of a type intended to defraud, misappropriate property or circumvent the law, by a third party, without any assistance from an internal employee.
   - Subcategories:
     * Theft and Fraud: Theft/robbery, forgery, check cashing fraud.
     * Systems Security: Hacking damage, theft of information (with financial loss).

3. Employment Practices and Workplace Safety (Category 3)
   - Loss events arising from acts inconsistent with employment, health or safety laws or agreements, from payment of personal injury claims, or from diversity / discrimination events.
   - Subcategories:
     * Employee Relations: Compensation, benefit, termination issues, organized labor activities.
     * Safe Environment: General liability, workplace safety, worker's compensation.
     * Diversity & Discrimination: All discrimination-related lawsuits or settlements.

4. Clients, Products and Business Practices (Category 4)
   - Loss events arising from an unintentional or negligent failure to meet a professional obligation to specific clients (including fiduciary and suitability requirements), or from the design of a product.
   - Subcategories:
     * Suitability, Disclosure & Fiduciary: Fiduciary breaches, disclosure issues, suitability/redlining, privacy breaches (client data), aggressive sales practices.
     * Improper Business or Market Practices: Market manipulation, insider trading (institution), antitrust, money laundering (institutional failures).
     * Product Flaws: Product defects, model errors in active products.
     * Selection, Sponsorship & Exposure: Client onboarding failures, failure to perform appropriate KYC.

5. Damage to Physical Assets (Category 5)
   - Loss events arising from the loss of or damage to physical assets from natural disaster or other events.
   - Subcategories:
     * Disasters and other events: Natural disasters, terrorism, vandalism, fires.

6. Business Disruption and System Failures (Category 6)
   - Loss events arising from disruption of business or system failures (software, hardware, telecommunications).
   - Subcategories:
     * Systems: Hardware failure, software bugs, telecommunication outages, utility disruptions.

7. Execution, Delivery and Process Management (Category 7)
   - Loss events arising from failed transaction processing or process management, from relations with vendors and vendors.
   - Subcategories:
     * Transaction Capture, Execution & Maintenance: Data entry errors, deadline missed, model risk, delivery failures, collateral management failures.
     * Monitoring and Reporting: Failed regulatory reporting, inaccurate management reports.
     * Customer Intake and Documentation: Incomplete files, missing customer signature, failed account setup.
     * Vendor Management: Third-party supplier performance failures, dispute, outsourcing failures.

--------------------------------------------------------------------------------
PART B: RACI RESPONSIBILITY MATRICES (RULES & SPECIFICATIONS)
--------------------------------------------------------------------------------

A RACI matrix is a critical tool for mapping responsibilities. In financial services, RACI roles must be defined with absolute precision to avoid regulatory challenges regarding ownership.

1. Responsible (R)
   - The role that actually performs the task or does the work.
   - There must be at least one "R" assigned for every task.
   - Responsibility can be shared among multiple individuals or teams, but excessive "R" assignments indicate process fragmentation.

2. Accountable (A)
   - The role with ultimate decision-making authority and ownership.
   - The Accountable role approves the work of the Responsible role.
   - Crucially: There must be EXACTLY ONE "A" for each process step. Accountable cannot be shared. Diluting accountability violates standard operational risk principles (and the UK Senior Managers and Certification Regime - SM&CR).

3. Consulted (C)
   - Key subject matter experts (SMEs) or stakeholders whose inputs are gathered prior to or during the task.
   - Consultation is a two-way communication channel.
   - Consulted roles do not have veto power, but their opinions must be formally documented.

4. Informed (I)
   - Stakeholders who are notified after the task is completed or the decision is made.
   - Communication is one-way (from R/A to I).
   - Information must be timely to allow downstream processes to adjust.

--------------------------------------------------------------------------------
PART C: MODEL RISK MANAGEMENT (MRM) GUIDELINES (SR 11-7 ALIGNED)
--------------------------------------------------------------------------------

Model risk is a distinct class of risk that arises when a financial institution uses quantitative methods, models, or algorithms (including AI/ML) to make business decisions.

1. Model Definition:
   - A quantitative method, system, or approach that applies statistical, economic, financial, or mathematical theories, techniques, and assumptions to process input data into quantitative estimates.

2. Model Life Cycle Stages:
   - Development & Implementation: Conceptual design, data selection, mathematical formulation, coding, and internal testing.
   - Independent Validation: A rigorous review conducted by a separate, independent validation function that challenges the model's logic, math, data quality, and software correctness.
   - Governance & Control: Ongoing monitoring, inventory maintenance, change control, and senior management reporting.

3. Model Validation Pillars:
   - Evaluation of Conceptual Soundness: Reviewing the theoretical foundations, assumptions, and mathematical structure.
   - Ongoing Monitoring: Checking if the model behaves as expected in production. Includes assessing model drift, backtesting (comparing predictions to actual outcomes), and stability index monitoring.
   - Outcomes Analysis: Quantitative testing of model performance (e.g., accuracy, precision, recall, confusion matrix analysis).

--------------------------------------------------------------------------------
PART D: CONTROL DESIGN AND TESTING EFFECTIVENESS
--------------------------------------------------------------------------------

Financial institutions must implement key controls to mitigate operational and compliance risks. Internal Audit (IA) and Risk Management test these controls periodically.

1. Control Classification:
   - Preventive Controls: Designed to stop errors or fraud before they occur (e.g., dual authorization, system validations, credit limit blocks).
   - Detective Controls: Designed to identify errors or fraud after they have occurred (e.g., reconciliations, audit trails, exception reports, post-transaction reviews).
   - Corrective Controls: Designed to remediate errors and resolve issues once they are detected.

2. Control Design Effectiveness (CDE):
   - An assessment of whether a control, if operated as designed, is capable of preventing or detecting the target risk.
   - To pass CDE, a control must have:
     * Clear, documented ownership.
     * Well-defined operating frequency (daily, weekly, monthly).
     * Clear thresholds for exception escalation.
     * An auditable evidence trail (e.g., signatures, log records).

3. Operating Effectiveness (OE):
   - An assessment of whether the control has operated consistently and as designed over a specified testing period (usually 3 to 12 months).
   - Tested using sampling methods (e.g., testing 25 occurrences of a daily control, or 25 occurrences of a monthly control if critical).

--------------------------------------------------------------------------------
PART E: DETAILED EU AI ACT SYSTEM SPECIFICATIONS (ARTICLES 9-15)
--------------------------------------------------------------------------------

Article 9: Risk Management System
- Establish a structured, continuous risk management system.
- Requirements include:
  1. Identify and analyze known and foreseeable risks associated with the high-risk AI system.
  2. Estimate and evaluate risks that may emerge when the AI system is used in accordance with its intended purpose and under conditions of reasonably foreseeable misuse.
  3. Design and test appropriate risk mitigation measures (e.g., technical solutions, human oversight controls).
  4. Ensure the system is tested to measure its performance against risk criteria (bias, error rates).

Article 10: Data and Data Governance
- Datasets used to train, validate, and test high-risk AI systems must meet strict data quality standards:
  1. Formulate clear design choices regarding data collection, cleaning, and preprocessing.
  2. Evaluate datasets for potential biases, particularly gender, racial, or age bias.
  3. Ensure datasets are representative, complete, and free of errors to the maximum extent possible.
  4. Formulate strategies to address data gaps (e.g., synthetic data generation, targeted data collection).

Article 11: Technical Documentation
- Technical documentation must include:
  1. A detailed description of the AI system's architecture, including mathematical formulas, statistical assumptions, and algorithmic logic.
  2. The input data specifications, training methods, and validation protocols.
  3. The performance metrics evaluated (accuracy, precision, recall, F1-score) and proof of benchmarking against state-of-the-art standards.
  4. Detailed instructions for human oversight, detailing user manuals and override protocols.

Article 12: Record-Keeping and Logs
- High-risk AI systems must automatically record logs throughout their lifetime.
- Logs must capture:
  1. The period of activation and execution.
  2. The input data processed and the resulting output.
  3. The identity of the human operator exercising oversight.
  4. Any system errors, warnings, or overrides.

Article 13: Transparency and Information
- High-risk AI systems must be designed to enable users to interpret outputs and use them correctly.
- Provide users with:
  1. Clear instructions for use, explaining technical capabilities and limitations.
  2. Specifications regarding expected accuracy, robustness, and cybersecurity levels.
  3. Information on the human oversight model and potential risks.

Article 14: Human Oversight Model
- High-risk AI systems must be designed so they can be effectively overseen by natural persons.
- Human oversight measures must ensure operators:
  1. Fully understand the capacities and limitations of the high-risk AI system.
  2. Remain aware of the tendency to rely blindly on AI outputs (automation bias).
  3. Can interpret the AI system's outputs correctly.
  4. Can decide, in any particular situation, not to use the AI system's outputs or otherwise override it.
  5. Can intervene and halt the system through a dedicated "kill-switch" or emergency stop.

Article 15: Accuracy, Robustness, and Cybersecurity
- High-risk AI systems must achieve appropriate levels of accuracy, robustness, and cybersecurity.
- Systems must be resilient against:
  1. Data drift (changes in input data patterns over time).
  2. Adversarial attacks (manipulation of inputs to trick the model).
  3. Model poisoning (corrupting training data).
  4. Feedback loops (where predictions influence future training data).

--------------------------------------------------------------------------------
PART F: DIGITAL OPERATIONAL RESILIENCE ACT (DORA) ICT INCIDENT TIMELINE
--------------------------------------------------------------------------------

1. Discovery and Logging (T0)
   - The moment an ICT incident is detected.
   - Logging must occur immediately, capturing date, time, affected system, and initial symptoms.

2. Classification (T0 + 4 Hours Maximum)
   - The incident must be classified using the 7 criteria defined in Article 17 within 4 hours of logging.
   - Classification determines if the incident is "Major" or "Minor".

3. Initial Notification (T0 + 24 Hours Maximum)
   - If classified as "Major", the initial notification must be sent to the competent regulatory authority.
   - The notification must include: description of the incident, affected functions, estimated impact, and initial mitigation steps.

4. Intermediate Report (Initial Notification + 1 Week Maximum)
   - Sent to update the authority on the progress of incident resolution, root-cause analysis, and any changes in the impact estimation.

5. Final Report (Incident Resolution + 1 Month Maximum)
   - Sent once the incident is fully resolved and normal operations are restored.
   - Must contain: detailed root-cause analysis, actual financial and operational impact, evidence of remediation, and preventative actions implemented.

--------------------------------------------------------------------------------
PART G: GDPR ARTICLE 22 STANDARD HUMAN OVERRIDE PROCESS (SHOP)
--------------------------------------------------------------------------------

When an automated decision-making (ADM) system produces legal or significant effects, the organization must follow this Standard Human Override Process (SHOP) to comply with GDPR Article 22:

1. Request Submission (Stage 1)
   - The customer submits a request to contest an automated decision (e.g., credit denial, account closure).
   - The system must route this request to the designated Human Review Panel (HRP) within 24 hours.

2. Initial Assessment (Stage 2)
   - The human reviewer retrieves the complete data profile used by the ADM system, including inputs, decision logic, and confidence scores.
   - The reviewer evaluates the customer's explanation and any supplemental documents provided.

3. Independent Review (Stage 3)
   - The human reviewer conducts an independent evaluation of the customer's risk profile.
   - The reviewer is explicitly forbidden from simply relying on the ADM output. They must exercise independent judgment.

4. Decision and Notification (Stage 4)
   - The human reviewer either confirms, modifies, or overrides the automated decision.
   - The customer is notified of the final decision, detailing the rationale behind the human override, within 15 calendar days.
   - The entire process, including the reviewer's justification, must be logged for internal audit and regulatory review.

================================================================================
"""
