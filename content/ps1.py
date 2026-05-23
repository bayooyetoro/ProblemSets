ps1 = {
    "number": 1,
    "title": "The Café That Lost Its Numbers",
    "estimated_time": "3–4 hours",
    "tags": ["Data Lifecycle", "Requirements Gathering", "DQ Audit"],
    "boss_quote": {
        "text": "Something is wrong. My best location — the Shoreditch branch — made less money in March than it did in February. But my staff swear they were busier. I've been tracking sales in a spreadsheet but I honestly don't know what to trust anymore. Can you figure out what's going on?",
        "attribution": "Marcus, Owner, Brewed Awakenings"
    },
    "context": "You've just been hired as a junior data analyst at Brewed Awakenings, a small coffee chain with 3 locations in London. On your first day, Marcus pulls you into a meeting and hands you a raw export from his point-of-sale system. This is everything he has.",
    "dataset": {
        "label": "The Dataset",
        "csv": """transaction_id, date, branch, item, quantity, unit_price, total, staff_id, payment_method
T001, 01/03/2024, Shoreditch, Flat White, 2, 3.50, 7.00, S12, Card
T002, 2024-03-02, shoreditch, Latte, 1, 4.00, 4.00, S12, card
T003, 03-03-2024, Shoreditch, Croissant, 3, 2.50, , S09, Cash
T004, 03/03/2024, Shoreditch, Flat White, 1, 3.50, 3.50, , Card
T001, 04/03/2024, Shoreditch, Espresso, 2, 2.80, 5.60, S12, Card
T005, 04/03/2024, SHOREDITCH, Latte, 1, 4.00, 4.50, S09, Cash
T006, 05/03/2024, Shoreditch, Flat White, 2, 3.50, 7.00, S14, Card
T007, , Shoreditch, Croissant, 2, 2.50, 5.00, S14, Card
T008, 06/03/2024, Shorditch, Latte, 1, 4.00, 4.00, S09, Cash
T009, 07/03/2024, Shoreditch, Espresso, -1, 2.80, -2.80, S12, Card
T010, 07/03/2024, Shoreditch, Flat White, 1, 3.50, 3.50, S12,
T011, 08/03/2024, Shoreditch, Green Tea, 2, two-fifty, 5.00, S09, Cash
T012, 08/03/2024, Shoreditch, Latte, 1, 4.00, 4.00, S09, Cash
T013, 09/03/2024, Shoreditch, Flat White, 999, 3.50, 3496.50, S14, Card
T014, 10/03/2024, Shoreditch, Croissant, 1, 2.50, 2.50, S12, Card"""
    },
    "parts": [
        {
            "id": "A",
            "title": "Requirements Gathering",
            "tasks": [
                "Rewrite Marcus's complaint as a formal business question — one clear, answerable sentence.",
                "List 5 specific questions you would ask Marcus in a follow-up meeting before doing any analysis. For each question, explain <em>why</em> that information matters to the analysis.",
                "Define what \"success\" looks like. What would you need to show Marcus to prove you've answered his question?"
            ]
        },
        {
            "id": "B",
            "title": "Data Inventory",
            "tasks": [
                "List every column in the dataset. For each one write:",
                ["What you <em>think</em> it represents", "What data type it should be (text, number, date, category, boolean, etc.)", "Whether it is <em>required</em> to answer Marcus's business question or just useful context"],
                "Are there any columns Marcus doesn't have that you would want? List at least 3 missing data points that would strengthen the analysis, and explain why each matters."
            ]
        },
        {
            "id": "C",
            "title": "Data Quality Audit",
            "tasks": [
                "Build a DQ Issue Log in this format:",
                ["Row | Column Affected | Issue Type | What You Found | Why It's a Problem | Your Recommendation"],
                "Issue types to look for:",
                ["Missing / Null values", "Wrong data type", "Inconsistent formatting", "Duplicate records", "Impossible / suspicious values", "Referential integrity"],
                "After completing the log, count how many issues fall into each category. Which issue type is most common? What does that tell you about how this data was collected?"
            ]
        },
        {
            "id": "D",
            "title": "Trustworthiness Verdict",
            "tasks": [
                "Write a short paragraph (100–150 words) addressed to Marcus that:",
                ["States whether the dataset is currently fit for answering his question", "Names the top 3 most critical issues that must be fixed before any conclusion is drawn", "Does NOT make up numbers or answer the original question"]
            ]
        }
    ],
    "deliverables": [
        "Part A: Written requirements document",
        "Part B: Data inventory table",
        "Part C: Completed DQ Issue Log + issue-type summary",
        "Part D: Written verdict paragraph"
    ]
}
