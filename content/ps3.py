ps3 = {
    "number": 3,
    "title": "The Supply Chain That Broke at the Border",
    "estimated_time": "5–6 hours",
    "tags": ["Full Data Lifecycle", "Multi-Source Validation", "Fitness for Purpose"],
    "boss_quote": {
        "text": "For every order placed in Q1 2024, did we deliver on time, and if not, how late were we — and why?",
        "attribution": "Dominique, Operations Director, VoltEdge Electronics"
    },
    "context": "VoltEdge Electronics imports components from suppliers in Germany and Taiwan and ships finished products to UK retailers. They use two separate systems: IRIS (internal order management, UK head office) and TrackFlow (third-party logistics platform). Dominique needs a dashboard built on combined data from both systems. No one has ever looked at these exports together before. You are the first.",
    "datasets": [
        {
            "label": "Dataset A — IRIS Order Management Export",
            "csv": """order_id, customer_id, customer_name, order_date, promised_delivery_date, product_code, units_ordered, unit_price_gbp, order_status, account_manager
ORD-1001, C044, Hartley Electronics, 2024-01-08, 2024-01-22, VE-TX400, 50, 18.50, Delivered, Sarah M
ORD-1002, C091, BrightTech Supplies, 2024-01-09, 2024-01-23, VE-TX400, 120, 18.50, Delivered, James K
ORD-1003, C044, Hartley Electronics, 2024-01-11, 2024-01-25, VE-RX200, 30, 42.00, Delivered, Sarah M
ORD-1004, C017, NovaMart Ltd, 2024-01-15, 2024-01-29, VE-TX400, 200, 17.90, In Transit, James K
ORD-1005, C091, BrightTech Supplies, 2024-01-18, 2024-02-01, VE-SX900, 15, 89.00, Cancelled, Sarah M
ORD-1006, C055, Apex Wholesale, 2024-01-22, 2024-02-05, VE-RX200, 60, 42.00, Delivered,
ORD-1007, C017, NovaMart Ltd, 2024-01-25, 2024-02-08, VE-TX400, 80, 18.50, Delivered, James K
ORD-1008, C044, Hartley Electronics, 2024-01-30, 2024-02-13, VE-SX900, 10, 89.00, Delivered, Sarah M
ORD-1009, C103, , 2024-02-01, 2024-02-15, VE-TX400, 500, 18.50, Delivered, James K
ORD-1010, C055, Apex Wholesale, 2024-02-03, 2024-02-10, VE-RX200, 25, 42.00, Delivered, Sarah M
ORD-1011, C091, BrightTech Supplies, 2024-02-07, 2024-02-21, VE-SX900, 5, 89.00, Delivered, Sarah M
ORD-1012, C044, Hartley Electronics, 2024-02-10, 2024-02-17, VE-TX400, 40, 18.50, Delivered, James K
ORD-1013, C017, NovaMart Ltd, 2024-02-14, 2024-03-01, VE-SX900, 20, 89.00, Delivered, James K
ORD-1014, C055, Apex Wholesale, 2024-02-20, 2024-02-27, VE-TX400, 75, 18.50, Processing, Sarah M
ORD-1015, C103, MetroLink Retail, 2024-02-22, 2024-03-08, VE-RX200, 90, 42.00, Delivered,"""
        },
        {
            "label": "Dataset B — TrackFlow Logistics Export",
            "csv": """shipment_ref, linked_order, despatch_date, actual_delivery_date, destination_postcode, units_shipped, carrier, delivery_status, delay_reason
SHP-8801, ORD-1001, 2024-01-12, 2024-01-22, EC2A 4NE, 50, FastFreight, Delivered,
SHP-8802, ORD-1002, 2024-01-13, 2024-01-26, M1 2JN, 120, NorthHaul, Delivered, Carrier delay
SHP-8803, ORD-1003, 2024-01-15, 2024-01-25, EC2A 4NE, 30, FastFreight, Delivered,
SHP-8804, ORD-1006, 2024-01-26, 2024-02-07, LS1 4AP, 60, FastFreight, Delivered, Customs hold
SHP-8805, ORD-1007, 2024-01-29, 2024-02-06, M1 2JN, 80, NorthHaul, Delivered,
SHP-8806, ORD-1008, 2024-02-03, 2024-02-13, EC2A 4NE, 10, FastFreight, Delivered,
SHP-8807, ORD-1009, 2024-02-05, 2024-02-19, SW1A 1AA, 500, DirectDrop, Delivered,
SHP-8808, ORD-1010, 2024-02-07, 2024-02-10, LS1 4AP, 25, FastFreight, Delivered,
SHP-8809, ORD-1011, 2024-02-11, 2024-02-28, M1 2JN, 5, NorthHaul, Delivered, Carrier delay
SHP-8810, ORD-1012, 2024-02-14, 2024-02-17, EC2A 4NE, 40, FastFreight, Delivered,
SHP-8811, ORD-1013, 2024-02-18, 2024-03-05, M1 2JN, 20, NorthHaul, Delivered, Weather
SHP-8812, ORD-1015, 2024-02-26, 2024-03-08, SW1A 1AA, 45, DirectDrop, Delivered,
SHP-8813, ORD-1015, 2024-02-27, 2024-03-09, SW1A 1AA, 45, FastFreight, Delivered,
SHP-8814, ORD-1002, 2024-01-13, 2024-01-26, M1 2JN, 120, NorthHaul, Delivered, Carrier delay"""
        }
    ],
    "parts": [
        {
            "id": "A",
            "title": "Scoping the Analysis",
            "tasks": [
                "Dominique's question contains ambiguity. Identify at least 4 assumptions buried in the phrase \"did we deliver on time, and if not, how late — and why?\" For each assumption, write the clarifying question you would ask and the impact on the analysis if it's answered differently.",
                "Map out the minimum viable dataset needed to answer Dominique's question. Which columns from which system are strictly necessary? Which are useful but optional? Which columns are present but irrelevant to this specific question?",
                "What third dataset or reference table does not exist in either export but would be essential for a complete analysis? Describe it, name its columns, and explain the gap it fills."
            ]
        },
        {
            "id": "B",
            "title": "Per-Dataset DQ Audit",
            "tasks": [
                "Audit IRIS (Dataset A). Flag every issue, categorise it, and state whether it blocks the analysis entirely or merely reduces confidence.",
                "Audit TrackFlow (Dataset B). Same format. Pay particular attention to:",
                ["Whether shipment quantities match order quantities", "Whether the logic between despatch, delivery, and promised dates holds", "Any records that should not exist"]
            ]
        },
        {
            "id": "C",
            "title": "Cross-System Integrity Check",
            "tasks": [
                "For every order in IRIS, determine whether a corresponding shipment exists in TrackFlow. Reconciliation table format:",
                ["Order ID | IRIS Status | Shipment Found? | Shipment Ref | Units Match? | DQ Issue"],
                "Identify orders where:",
                ["IRIS says \"Delivered\" but no shipment record exists in TrackFlow", "TrackFlow has a shipment but IRIS does not show a matching order", "The same order has multiple shipment records — is that a DQ issue or a legitimate scenario?"]
            ]
        },
        {
            "id": "D",
            "title": "On-Time Delivery Assessment",
            "tasks": [
                "For every order you can confidently match between systems, produce a table:",
                ["Order ID | Promised Date | Actual Delivery Date | On Time? | Days Late | Confidence Level | Blocker (if indeterminate)"],
                "Write a Data Fitness Report (200–250 words) addressed to Dominique that:",
                ["States whether the combined dataset is fit for building the on-time delivery dashboard", "Quantifies: how many orders can be fully assessed vs. how many cannot and why", "Recommends exactly 3 specific, actionable data governance actions"]
            ]
        }
    ],
    "stretch_challenge": {
        "title": "⚡ Stretch Challenge — Optional, Ungraded",
        "content": "Dominique also asks: 'Which carrier has the worst delay rate?' Write a short paragraph explaining why the current data cannot reliably answer this question yet, and what additional data or fixes would be needed before it could."
    },
    "deliverables": [
        "Part A: Scoping document (assumptions, data map, missing dataset)",
        "Part B: Two DQ Issue Logs with blocking severity rating",
        "Part C: Reconciliation table + anomaly analysis",
        "Part D: On-time assessment table + Data Fitness Report"
    ]
}