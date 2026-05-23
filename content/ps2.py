ps2 = {
    "number": 2,
    "title": "The Clinic That Couldn't Count Its Patients",
    "estimated_time": "4–5 hours",
    "tags": ["Data Quality Validation", "Business Rules", "Data Types"],
    "boss_quote": {
        "text": "I'm confident we hit 300 patients. But the auditor rejected our last submission and said the data had 'integrity issues.' I don't know what that means. I just need this fixed before the deadline.",
        "attribution": "Priya, Admin Manager, Northgate Walk-In Clinic"
    },
    "context": "Northgate Walk-In Clinic runs a government-funded programme. To continue receiving funding, they must submit a quarterly report proving they treated at least 300 unique patients and that no patient waited more than 4 hours from arrival to being seen. Priya compiled records from two sources: the digital booking system and a paper sign-in log typed up manually each week. You have been brought in to validate the data before re-submission.",
    "datasets": [
        {
            "label": "Dataset A — Digital Booking System Export",
            "csv": """patient_id, first_name, last_name, dob, registration_date, arrival_time, seen_time, wait_minutes, condition_category
P001, James, Okafor, 15/06/1989, 2024-01-03, 09:15, 10:05, 50, Minor Injury
P002, Amara, Singh, 1990-07-22, 2024-01-03, 09:40, 13:55, 255, Respiratory
P003, James, Okafor, 15/06/1989, 2024-01-03, 11:00, 11:45, 45, Minor Injury
P004, Helen, Wright, 30/02/1985, 2024-01-04, 08:30, 09:10, 40, Dermatology
P005, Tom, Nguyen, 12/11/2009, 2024-01-04, 14:00, 14:30, 30, Minor Injury
P006, , Davies, 05/03/1978, 2024-01-05, 10:20, 10:55, 35, Respiratory
P007, Sarah, Chen, 22/08/1995, 2024-01-05, 16:00, 15:30, -30, Mental Health
P008, Marcus, O'Brien, 07/01/2031, 2024-01-06, 09:00, 10:15, 75, Minor Injury
P009, Fatima, Al-Hassan, 19/04/1983, 2024-01-06, 11:30, 13:00, 90, Dermatology
P010, Fatima, Al-Hassan, 19/04/1983, 2024-01-07, 11:30, 13:00, 90, Dermatology
P011, David, Park, 03/12/1967, 2024-01-07, 08:45, 09:30, 45, Respiratory
P012, Lucy, Thornton, 28/09/2019, 2024-01-08, 10:00, 10:40, 40, Minor Injury
P013, Raj, Patel, 14/02/1992, 2024-01-08, 13:15, 17:45, 270, Respiratory
P014, Nora, Kim, 31/11/1988, 2024-01-09, 09:20, 10:00, 40, Dermatology
P015, Tom, Nguyen, 12/11/2009, 2024-01-09, 15:00, 15:45, 45, Minor Injury"""
        },
        {
            "label": "Dataset B — Manual Paper Log (Typed Up)",
            "csv": """log_ref, full_name, date_of_birth, visit_date, arrival, seen, category
ML-001, James Okafor, 15/06/1989, 03/01/2024, 9:15am, 10:05am, minor injury
ML-002, Amara Singh, 22/07/1990, 03/01/2024, 9:40am, 1:55pm, Respiratory
ML-003, Helen Wright, 30/02/1985, 04/01/2024, 8:30am, 9:10am, derm
ML-004, Tom Nguyen, 12/11/2009, 04/01/2024, 2:00pm, 2:30pm, Minor Injury
ML-005, sarah chen, 22/08/1995, 05/01/2024, 4:00pm, 3:30pm, mental health
ML-006, Fatima Al Hassan, 19/04/1983, 06/01/2024, 11:30am, 1:00pm, Dermatology
ML-007, David Park, 03/12/1967, 07/01/2024, 8:45am, 9:30am, Respiratory
ML-008, Raj Patel, 14/02/1992, 08/01/2024, 1:15pm, 5:45pm, respiratory
ML-009, Oliver Bennett, 07/09/2001, 08/01/2024, 10:30am, 11:15am, Minor Injury
ML-010, Nora Kim, 31/11/1988, 09/01/2024, 9:20am, 10:00am, Dermatology
ML-011, Lucy Thornton, 28/09/2019, 08/01/2024, 10:00am, 10:40am, Minor Injury
ML-012, Isabelle Moreau, 14/05/1975, 09/01/2024, 2:15pm, 3:00pm, Dermatology
ML-013, Tom Nguyen, 12/11/2009, 09/01/2024, 3:00pm, 3:45pm, Minor Injury"""
        }
    ],
    "parts": [
        {
            "id": "A",
            "title": "Define the Validation Rules",
            "tasks": [
                "List every column across both datasets. For each column write:",
                ["The correct data type", "Any business rule that applies (e.g. \"seen_time must always be after arrival_time\")", "Whether it is critical for the funding report or supplementary"],
                "The funding report requires unique patients and wait times under 4 hours. Write out exactly how you would define:",
                ["\"Unique patient\" — what combination of fields would you use to identify a distinct person? Justify your choice.", "\"Wait time\" — how should it be calculated from the available data? Is the wait_minutes field trustworthy? Why or why not?"]
            ]
        },
        {
            "id": "B",
            "title": "Single-Dataset DQ Audit",
            "tasks": [
                "Audit Dataset A only first. Produce a DQ Issue Log. Focus especially on:",
                ["Impossible dates (both DOB and calendar dates)", "Business rule violations (wait time logic, time sequence)", "Duplicate patient appearances — same visit or different visits? How do you know?", "Values that could cause the clinic to incorrectly pass or fail the funding threshold"],
                "Do the same for Dataset B. Note that formatting differences between datasets are expected — focus on issues <em>within</em> Dataset B itself."
            ]
        },
        {
            "id": "C",
            "title": "Cross-Dataset Reconciliation",
            "tasks": [
                "Match records between Dataset A and Dataset B representing the same visit by the same patient. Table format:",
                ["Dataset A Row | Dataset B Row | Match Confidence (High/Medium/Low) | Evidence | Discrepancy Found?"],
                "Identify patients who appear in one dataset but not the other. For each unmatched record, state:",
                ["Which dataset it is in", "Whether it should be included in the funding submission and why"]
            ]
        },
        {
            "id": "D",
            "title": "Funding Report Assessment",
            "tasks": [
                "Based on your analysis (do not clean or fix the data — assess it as-is):",
                ["What is the maximum credible unique patient count you can confirm from the combined data?", "How many records have wait time violations (over 240 minutes) that would flag the clinic?", "Can the clinic re-submit with confidence? Write a 3-bullet recommendation to Priya."]
            ]
        }
    ],
    "deliverables": [
        "Part A: Validation rules document",
        "Part B: Two DQ Issue Logs",
        "Part C: Reconciliation table + unmatched record analysis",
        "Part D: Funding assessment memo (bullet format is fine)"
    ]
}
