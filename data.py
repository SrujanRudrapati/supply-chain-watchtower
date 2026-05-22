"""
Sample data for the supply chain system.
In production, this would come from actual databases/APIs.
"""

# Historical inventory data for forecasting (last 12 weeks)
INVENTORY_HISTORY = [
    {"week": 1, "product_id": "SKU-A100", "units_sold": 450, "stock_level": 2100},
    {"week": 2, "product_id": "SKU-A100", "units_sold": 520, "stock_level": 1580},
    {"week": 3, "product_id": "SKU-A100", "units_sold": 480, "stock_level": 1100},
    {"week": 4, "product_id": "SKU-A100", "units_sold": 610, "stock_level": 490},
    {"week": 5, "product_id": "SKU-A100", "units_sold": 550, "stock_level": 1940},
    {"week": 6, "product_id": "SKU-A100", "units_sold": 590, "stock_level": 1350},
    {"week": 7, "product_id": "SKU-A100", "units_sold": 470, "stock_level": 880},
    {"week": 8, "product_id": "SKU-A100", "units_sold": 640, "stock_level": 240},
    {"week": 9, "product_id": "SKU-A100", "units_sold": 580, "stock_level": 1660},
    {"week": 10, "product_id": "SKU-A100", "units_sold": 530, "stock_level": 1130},
    {"week": 11, "product_id": "SKU-A100", "units_sold": 670, "stock_level": 460},
    {"week": 12, "product_id": "SKU-A100", "units_sold": 600, "stock_level": 1860},
    
    {"week": 1, "product_id": "SKU-B200", "units_sold": 320, "stock_level": 1800},
    {"week": 2, "product_id": "SKU-B200", "units_sold": 340, "stock_level": 1460},
    {"week": 3, "product_id": "SKU-B200", "units_sold": 380, "stock_level": 1080},
    {"week": 4, "product_id": "SKU-B200", "units_sold": 360, "stock_level": 720},
    {"week": 5, "product_id": "SKU-B200", "units_sold": 410, "stock_level": 1310},
    {"week": 6, "product_id": "SKU-B200", "units_sold": 390, "stock_level": 920},
    {"week": 7, "product_id": "SKU-B200", "units_sold": 350, "stock_level": 570},
    {"week": 8, "product_id": "SKU-B200", "units_sold": 420, "stock_level": 150},
    {"week": 9, "product_id": "SKU-B200", "units_sold": 400, "stock_level": 1550},
    {"week": 10, "product_id": "SKU-B200", "units_sold": 370, "stock_level": 1180},
    {"week": 11, "product_id": "SKU-B200", "units_sold": 430, "stock_level": 750},
    {"week": 12, "product_id": "SKU-B200", "units_sold": 380, "stock_level": 370},
]

# Shipping logs and supply chain events for RAG
SHIPPING_LOGS = [
    {
        "timestamp": "2024-05-15 08:23:00",
        "event": "Container ship MV Pacific Star departed Shanghai with 2,400 units SKU-A100. Expected arrival Long Beach: May 29.",
        "route": "Shanghai-Long Beach",
        "carrier": "Pacific Freight Lines"
    },
    {
        "timestamp": "2024-05-16 14:45:00",
        "event": "Severe weather warning issued for Pacific shipping lanes. Typhoon Mawar may cause 3-5 day delays.",
        "route": "Shanghai-Long Beach",
        "carrier": "Multiple carriers affected"
    },
    {
        "timestamp": "2024-05-17 09:12:00",
        "event": "Port of Los Angeles reports congestion. Average wait time now 4.5 days vs normal 1.2 days.",
        "route": "N/A",
        "carrier": "N/A"
    },
    {
        "timestamp": "2024-05-18 16:30:00",
        "event": "Trucking company Delta Logistics reports driver shortage. 30% capacity reduction for next 2 weeks.",
        "route": "West Coast distribution",
        "carrier": "Delta Logistics"
    },
    {
        "timestamp": "2024-05-19 11:05:00",
        "event": "SKU-B200 supplier in Vietnam announces factory maintenance shutdown May 25-30. Production halt expected.",
        "route": "Vietnam-US",
        "carrier": "N/A"
    },
    {
        "timestamp": "2024-05-20 07:50:00",
        "event": "Rail freight from Chicago to Phoenix running 18 hours behind schedule due to track maintenance.",
        "route": "Chicago-Phoenix",
        "carrier": "Union Pacific"
    },
    {
        "timestamp": "2024-05-20 13:22:00",
        "event": "Alternative supplier in Taiwan confirmed capacity for 1,800 units SKU-B200. Lead time: 14 days.",
        "route": "Taiwan-US",
        "carrier": "Evergreen Marine"
    },
    {
        "timestamp": "2024-05-21 10:15:00",
        "event": "Fuel surcharge increased by 12% across all carriers due to oil price spike.",
        "route": "All routes",
        "carrier": "Industry-wide"
    },
    {
        "timestamp": "2024-05-21 15:40:00",
        "event": "Warehouse in Memphis reports HVAC failure. Temperature-sensitive inventory at risk.",
        "route": "N/A",
        "carrier": "N/A"
    },
    {
        "timestamp": "2024-05-22 08:00:00",
        "event": "Customs clearance delays at Port of Seattle. New agricultural inspection protocols add 2-3 days.",
        "route": "Asia-Seattle",
        "carrier": "All carriers"
    },
]

# Current warehouse locations and capacities
WAREHOUSE_DATA = {
    "WH-Phoenix-01": {"capacity": 5000, "current_stock": 2800, "location": "Phoenix, AZ"},
    "WH-Chicago-02": {"capacity": 7500, "current_stock": 4200, "location": "Chicago, IL"},
    "WH-Atlanta-03": {"capacity": 6000, "current_stock": 3100, "location": "Atlanta, GA"},
}
