"""Content for the fictional company "Nimbus Technologies Pvt. Ltd." used as the demo corpus.

Each document is a list of sections: (heading, [paragraphs]). Bullet lines start with "- ".
All amounts use INR so that the text renders in every output format (PDF core fonts lack the rupee glyph).
"""

COMPANY = "Nimbus Technologies Pvt. Ltd."

DOCUMENTS = {
    # ------------------------------------------------------------------ PDF
    "Leave_Policy.pdf": {
        "title": "Leave Policy",
        "version": "Version 3.2 | Effective 1 April 2026 | Owner: Human Resources",
        "sections": [
            ("1. Purpose and Scope", [
                "This policy sets out the types of leave available to employees of Nimbus Technologies Pvt. Ltd. "
                "It applies to all full-time and part-time employees on the company payroll in India. Interns and "
                "contract staff are governed by their individual agreements.",
                "The leave year runs from 1 January to 31 December.",
            ]),
            ("2. Earned Leave (Privileged Leave)", [
                "Full-time employees accrue 18 days of Earned Leave (EL) per leave year, credited at 1.5 days at the "
                "start of each month. Employees joining mid-year receive a pro-rated entitlement.",
                "Earned Leave must be applied for at least 7 calendar days in advance through the HRMS portal "
                "(NimbusHR) and approved by the reporting manager. For leave of 5 or more consecutive working days, "
                "apply at least 21 days in advance.",
            ]),
            ("3. Carry-Forward and Encashment", [
                "Unused Earned Leave can be carried forward to the next leave year up to a maximum of 30 days. "
                "Any balance above 30 days on 31 December lapses automatically.",
                "Employees may encash up to 10 days of Earned Leave once per year during the March payroll cycle, "
                "provided at least 15 days remain in their balance after encashment. Encashment is calculated on "
                "basic salary only.",
                "At separation, the accumulated Earned Leave balance (up to 30 days) is encashed in the full and "
                "final settlement.",
                "Casual Leave and Sick Leave cannot be carried forward or encashed.",
            ]),
            ("4. Casual Leave", [
                "Employees receive 8 days of Casual Leave (CL) per year for short, unplanned personal needs. "
                "Casual Leave cannot be taken for more than 3 consecutive days and cannot be combined with "
                "Earned Leave.",
            ]),
            ("5. Sick Leave", [
                "Employees receive 10 days of Sick Leave (SL) per year. A medical certificate from a registered "
                "medical practitioner is required for sick leave exceeding 2 consecutive days.",
            ]),
            ("6. Maternity, Paternity and Adoption Leave", [
                "- Maternity leave: 26 weeks of paid leave for the first two children, and 12 weeks for the third "
                "child onwards, in line with the Maternity Benefit Act.",
                "- Paternity leave: 10 working days of paid leave, to be availed within 3 months of the child's birth.",
                "- Adoption leave: 12 weeks of paid leave for adopting a child below 3 months of age.",
            ]),
            ("7. Bereavement and Special Leave", [
                "Employees receive up to 5 working days of paid bereavement leave on the death of an immediate "
                "family member (spouse, child, parent, sibling or parent-in-law).",
                "Employees may take 1 day of paid leave to vote in national or state elections.",
            ]),
            ("8. Public Holidays", [
                "The company observes 12 public holidays per year. The holiday calendar is published on NimbusHR "
                "in December for the following year and may vary by office location.",
            ]),
            ("9. Leave Without Pay", [
                "Leave without pay (LWP) of up to 30 days may be granted after all applicable leave balances are "
                "exhausted, subject to approval by the reporting manager and the HR Business Partner.",
            ]),
        ],
    },
    "Travel_Policy.pdf": {
        "title": "Domestic and International Travel Policy",
        "version": "Version 2.0 | Effective 1 January 2026 | Owner: Finance and Administration",
        "sections": [
            ("1. Approval of Travel", [
                "All business travel must be pre-approved by the reporting manager through the Travel Desk module "
                "on NimbusHR. International travel additionally requires approval from the Department Head and the "
                "Chief Financial Officer.",
                "Bookings must be made through the company Travel Desk at least 14 days in advance for domestic "
                "travel and 30 days in advance for international travel, except in emergencies.",
            ]),
            ("2. Mode of Travel", [
                "- Grade L1 to L3: economy class air travel for journeys over 500 km; AC 2-tier rail otherwise.",
                "- Grade L4 and above: economy class air travel for all domestic trips; premium economy for "
                "international flights longer than 8 hours.",
                "- Business class is permitted only for the CXO team.",
            ]),
            ("3. Hotel Accommodation (per night)", [
                "- Metro cities (Mumbai, Delhi NCR, Bengaluru, Chennai, Hyderabad, Kolkata, Pune): up to INR 7,000 "
                "for L1-L3 and up to INR 10,000 for L4 and above.",
                "- Other cities: up to INR 4,500 for L1-L3 and up to INR 7,000 for L4 and above.",
                "- International: as per the city-specific limits published by the Travel Desk.",
            ]),
            ("4. Daily Allowance", [
                "A per diem allowance covers meals and local incidentals: INR 1,500 per day in metro cities and "
                "INR 1,000 per day in other cities. For international travel, the per diem is USD 60 per day.",
                "Alcohol, personal entertainment, laundry for trips under 4 nights and in-room movies are not "
                "reimbursable.",
            ]),
            ("5. Local Conveyance", [
                "App-based cabs (economy category) are reimbursed at actuals with receipts. Use of a personal car "
                "is reimbursed at INR 12 per km and a two-wheeler at INR 5 per km.",
            ]),
            ("6. Expense Claims", [
                "Expense claims must be submitted on NimbusHR within 15 days of returning from travel, with "
                "itemised receipts for every expense above INR 500. Claims submitted after 60 days will not be "
                "processed.",
                "Approved claims are reimbursed in the next payroll cycle.",
            ]),
            ("7. Travel Advance", [
                "Employees may request a travel advance of up to 75% of the estimated trip cost. Advances must be "
                "settled within 15 days of return; unsettled advances are recovered from salary.",
            ]),
        ],
    },
    "IT_Security_Policy.pdf": {
        "title": "IT and Information Security Policy",
        "version": "Version 4.1 | Effective 1 March 2026 | Owner: Chief Information Security Officer",
        "sections": [
            ("1. Acceptable Use", [
                "Company devices, networks and accounts are provided for business purposes. Limited personal use "
                "is permitted if it does not interfere with work, consume excessive bandwidth or breach any law.",
                "Installing unlicensed or pirated software is strictly prohibited. Software not in the approved "
                "catalogue must be requested through the IT Service Desk portal.",
            ]),
            ("2. Passwords and Authentication", [
                "Passwords must be at least 14 characters long and must not reuse any of the last 5 passwords. "
                "Passwords expire every 90 days.",
                "Multi-factor authentication (MFA) is mandatory for email, VPN, NimbusHR and all cloud applications.",
                "Accounts are locked for 30 minutes after 5 consecutive failed login attempts.",
            ]),
            ("3. Laptops and Devices", [
                "Every employee is issued a company laptop with full-disk encryption and endpoint protection. "
                "Laptops are refreshed every 4 years.",
                "Lost or stolen devices must be reported to the IT Service Desk within 2 hours of discovery, "
                "followed by a police complaint copy within 48 hours.",
            ]),
            ("4. Bring Your Own Device (BYOD)", [
                "Personal mobile phones may access company email and Microsoft Teams only after enrolment in the "
                "Mobile Device Management (MDM) solution. Personal laptops must not be used to access company "
                "systems.",
            ]),
            ("5. Data Classification", [
                "- Public: may be shared externally.",
                "- Internal: for employees only.",
                "- Confidential: restricted to named teams; must be encrypted when shared outside the company.",
                "- Restricted: customer financial data and personal data; access only on need-to-know basis with "
                "approval of the data owner.",
                "Uploading Confidential or Restricted data to personal cloud storage or public AI tools is prohibited.",
            ]),
            ("6. Remote Access", [
                "Remote access to internal systems is allowed only through the company VPN. Public Wi-Fi may be used "
                "only with the VPN connected.",
            ]),
            ("7. Reporting Security Incidents", [
                "Suspected phishing emails must be reported using the 'Report Phishing' button in Outlook. Any other "
                "security incident must be reported to security@nimbustech.example or on extension 4444 immediately.",
            ]),
            ("8. IT Support", [
                "The IT Service Desk operates 24x7. P1 (critical) tickets have a response time of 30 minutes; "
                "P3 (standard) tickets are responded to within 8 business hours.",
            ]),
        ],
    },
    # ------------------------------------------------------------------ DOCX
    "Employee_Handbook.docx": {
        "title": "Employee Handbook",
        "version": "Edition 2026 | Owner: Human Resources",
        "sections": [
            ("Welcome", [
                "Welcome to Nimbus Technologies Pvt. Ltd. This handbook summarises how we work, what you can expect "
                "from the company and what the company expects from you. Detailed rules are in the individual "
                "policies on NimbusHR; where they differ from this handbook, the specific policy prevails.",
            ]),
            ("Working Hours and Attendance", [
                "The standard work week is 5 days, Monday to Friday, with 9 working hours per day including a "
                "1-hour lunch break. Core collaboration hours are 11:00 AM to 4:00 PM IST, during which employees "
                "are expected to be available.",
                "Attendance is recorded through the NimbusHR app. Three late check-ins (after 11:00 AM) in a month "
                "are treated as half a day of Casual Leave.",
            ]),
            ("Hybrid Work", [
                "Employees follow a hybrid model and must work from the office at least 3 days per week. Teams "
                "agree their anchor days with their manager. Fully remote arrangements require approval from the "
                "Department Head and HR.",
                "Employees working from home receive a one-time home office allowance of INR 15,000 and a monthly "
                "internet reimbursement of up to INR 1,000.",
            ]),
            ("Probation and Confirmation", [
                "New employees serve a probation period of 6 months. Confirmation is based on the manager's review. "
                "Probation may be extended once by up to 3 months.",
            ]),
            ("Notice Period", [
                "The notice period during probation is 30 days. After confirmation, the notice period is 60 days "
                "for grades L1 to L3 and 90 days for L4 and above. Earned Leave cannot be used to offset the notice "
                "period without the manager's approval.",
            ]),
            ("Performance Reviews", [
                "Performance is reviewed twice a year: a mid-year check-in in October and an annual review in "
                "April. Ratings use a 5-point scale. Annual increments and promotions are effective from 1 July.",
            ]),
            ("Payroll", [
                "Salaries are credited on the last working day of each month. Payslips and Form 16 are available on "
                "NimbusHR. Tax-saving investment declarations must be submitted by 15 May and proofs by 31 January.",
            ]),
            ("Grievance Redressal", [
                "Employees may raise a grievance with their HR Business Partner or through the confidential "
                "grievance form on NimbusHR. Grievances are acknowledged within 2 working days and resolved within "
                "15 working days wherever possible.",
            ]),
            ("Learning and Development", [
                "Each employee has an annual learning budget of INR 40,000 for approved courses and certifications. "
                "If the company sponsors a certification costing more than INR 1,00,000, the employee must sign a "
                "service bond of 12 months.",
            ]),
        ],
    },
    "Benefits_Guide.docx": {
        "title": "Employee Benefits Guide",
        "version": "Plan Year 2026-27 | Owner: Total Rewards Team",
        "sections": [
            ("Group Medical Insurance", [
                "All employees are covered under the Group Medical Insurance (GMC) policy from the date of joining. "
                "The base sum insured is INR 5,00,000 per family per year on a floater basis.",
                "Covered family members: employee, spouse and up to two children. Parents or parents-in-law can be "
                "added at the employee's cost through the voluntary parental cover.",
                "Pre-existing diseases are covered from day one. Maternity expenses are covered up to INR 75,000 "
                "for normal delivery and INR 1,00,000 for C-section.",
                "Employees can opt for a top-up cover of an additional INR 10,00,000 at a subsidised premium "
                "deducted from salary.",
            ]),
            ("Group Term Life and Accident Insurance", [
                "Group Term Life cover is 3 times the employee's annual CTC. Group Personal Accident cover is "
                "INR 50,00,000 for accidental death or permanent total disability.",
            ]),
            ("Provident Fund and Gratuity", [
                "The company contributes 12% of basic salary to the Employees' Provident Fund (EPF). Employees may "
                "make additional voluntary contributions (VPF).",
                "Gratuity is payable on completion of 5 years of continuous service, as per the Payment of Gratuity "
                "Act.",
            ]),
            ("National Pension System (NPS)", [
                "Employees may opt to have up to 10% of basic salary contributed to NPS as part of their CTC under "
                "the corporate NPS model.",
            ]),
            ("Wellness Benefits", [
                "- Annual health check-up at empanelled hospitals for employees above 30 years of age.",
                "- Employee Assistance Programme (EAP): free and confidential counselling for employees and "
                "dependants, available 24x7.",
                "- Gym or fitness reimbursement of up to INR 12,000 per year.",
            ]),
            ("Meal and Other Allowances", [
                "Employees receive meal cards worth INR 2,200 per month. Employees working a night shift receive a "
                "shift allowance of INR 400 per night.",
            ]),
            ("Employee Referral Bonus", [
                "Employees who refer a candidate who is hired receive a referral bonus of INR 50,000 for L1-L3 "
                "positions and INR 1,00,000 for L4 and above, paid after the new hire completes 90 days.",
            ]),
            ("Enrolment and Changes", [
                "Benefit enrolment opens every April. Mid-year changes are allowed only on a life event such as "
                "marriage or the birth of a child, and must be made within 30 days of the event.",
            ]),
        ],
    },
    # ------------------------------------------------------------------ Markdown
    "Code_of_Conduct.md": {
        "title": "Code of Conduct",
        "version": "Version 5.0 | Approved by the Board on 15 February 2026 | Owner: Legal and Compliance",
        "sections": [
            ("Our Commitment", [
                "Every employee, director and contractor of Nimbus Technologies Pvt. Ltd. is expected to act with "
                "integrity, respect and accountability. Violations may lead to disciplinary action, up to and "
                "including termination of employment.",
            ]),
            ("Respect at the Workplace", [
                "We do not tolerate discrimination or harassment based on gender, religion, caste, age, disability, "
                "sexual orientation or any other protected characteristic.",
                "Complaints of sexual harassment are handled by the Internal Committee (IC) constituted under the "
                "POSH Act, 2013. Complaints can be submitted to ic@nimbustech.example within 3 months of the "
                "incident. The IC completes its inquiry within 90 days.",
            ]),
            ("Conflicts of Interest", [
                "Employees must disclose any situation where their personal interests could conflict with the "
                "company's interests, including relatives working for vendors or competitors.",
                "Outside employment or paid consulting work requires prior written approval from HR and the "
                "Department Head.",
            ]),
            ("Gifts and Hospitality", [
                "Employees may accept gifts from business partners only if the value does not exceed INR 3,000 per "
                "occasion. Gifts above this value must be declared to Compliance within 7 days and may need to be "
                "returned. Cash or cash equivalents (gift cards, vouchers) must never be accepted.",
            ]),
            ("Anti-Bribery and Corruption", [
                "Offering, giving or accepting bribes, kickbacks or facilitation payments is strictly prohibited, "
                "regardless of local custom.",
            ]),
            ("Insider Trading and Confidentiality", [
                "Employees must not trade in securities of any company on the basis of unpublished price-sensitive "
                "information obtained through work. Confidential information must be protected during and after "
                "employment.",
            ]),
            ("Social Media", [
                "Only authorised spokespersons may speak on behalf of the company. Employees must not post "
                "confidential information or comments about clients on social media.",
            ]),
            ("Whistleblower Policy", [
                "Concerns about unethical behaviour, fraud or policy violations can be reported anonymously through "
                "the Ethics Helpline at 1800-200-4455 or ethics@nimbustech.example. Retaliation against anyone who "
                "raises a concern in good faith is prohibited.",
            ]),
        ],
    },
    "Company_FAQ.md": {
        "title": "Frequently Asked Questions",
        "version": "Last updated: 1 October 2026 | Owner: People Operations",
        "sections": [
            ("Who do I contact for payroll queries?", [
                "Raise a ticket under 'Payroll' on NimbusHR or email payroll@nimbustech.example. Queries are "
                "answered within 3 working days.",
            ]),
            ("How do I get my laptop repaired?", [
                "Log a ticket on the IT Service Desk portal or call extension 2000. A loaner laptop is provided if "
                "the repair takes more than one working day.",
            ]),
            ("Can I work from another city for a few weeks?", [
                "Yes, temporary remote work from another city within India is allowed for up to 30 days per year "
                "with your manager's approval. Working from outside India requires prior approval from HR and Legal "
                "for tax and compliance reasons.",
            ]),
            ("How do I add my newborn to the medical insurance?", [
                "Update your dependants on NimbusHR under Benefits > Life Events within 30 days of the birth and "
                "upload the birth certificate. Coverage starts from the date of birth.",
            ]),
            ("Where are the offices located?", [
                "Nimbus Technologies has offices in Bengaluru (headquarters), Pune and Gurugram. Office hours are "
                "8:00 AM to 8:00 PM on working days.",
            ]),
            ("Is there a cafeteria and transport facility?", [
                "All offices have a subsidised cafeteria. Shuttle buses run from major metro stations in Bengaluru "
                "and Gurugram. Employees leaving after 9:00 PM can book a company cab from the NimbusHR app.",
            ]),
            ("How do I request a salary certificate or employment letter?", [
                "Request it on NimbusHR under Documents > Letters. Digitally signed letters are issued within "
                "2 working days.",
            ]),
            ("What is the dress code?", [
                "Business casual on regular working days. Formal attire is expected for client meetings. Fridays "
                "are casual.",
            ]),
        ],
    },
    # ------------------------------------------------------------------ Plain text
    "Remote_Work_Policy.txt": {
        "title": "Remote Work and Hybrid Policy",
        "version": "Version 1.4 | Effective 1 June 2026 | Owner: Human Resources",
        "sections": [
            ("Eligibility", [
                "Employees who have completed their probation are eligible for hybrid work. Employees on a "
                "performance improvement plan (PIP) may be required to work from the office full-time.",
            ]),
            ("Office Attendance", [
                "The minimum office attendance is 3 days per week, measured as a monthly average of 12 days. "
                "Attendance below this threshold for two consecutive months is flagged to the Department Head.",
            ]),
            ("Home Office Setup", [
                "Remote and hybrid employees receive a one-time home office allowance of INR 15,000 for a chair, "
                "desk or monitor, claimable within 90 days of becoming eligible. Internet charges are reimbursed up "
                "to INR 1,000 per month.",
            ]),
            ("Availability and Communication", [
                "Employees working remotely must be reachable on Microsoft Teams during core hours (11:00 AM to "
                "4:00 PM IST) and keep their calendar status up to date.",
            ]),
            ("Security While Working Remotely", [
                "Employees must connect through the company VPN, lock their screen when away and must not work on "
                "Confidential data in public places. See the IT and Information Security Policy for details.",
            ]),
            ("Working from Abroad", [
                "Working from outside India is not permitted without prior written approval from HR and Legal. "
                "Approved stays are limited to 15 working days per year.",
            ]),
        ],
    },
}
