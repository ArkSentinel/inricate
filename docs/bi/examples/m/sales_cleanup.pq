// Power Query M pipeline matching the etl-transform M subset (MContext::eval_script).
// Filters sales rows from Documentation/datasets/sales.csv where Amount >= 300,
// computes NetPerUnit = Amount / Quantity, groups by ProductID, and sorts ascending.
let
    Sales = #table(
        {"SaleID", "OrderDate", "ProductID", "Quantity", "Discount", "Amount"},
        {
            {101, #date(2025, 1, 5), 1, 2, 0.00, 2400.00},
            {102, #date(2025, 1, 12), 2, 5, 0.10, 112.50},
            {103, #date(2025, 1, 20), 3, 3, 0.00, 360.00},
            {104, #date(2025, 2, 3), 4, 1, 0.00, 450.00},
            {105, #date(2025, 2, 14), 1, 1, 0.05, 1140.00},
            {106, #date(2025, 2, 22), 5, 4, 0.00, 180.00},
            {107, #date(2025, 3, 8), 6, 2, 0.10, 1080.00},
            {108, #date(2025, 3, 15), 2, 10, 0.00, 250.00},
            {109, #date(2025, 3, 27), 4, 2, 0.05, 855.00},
            {110, #date(2025, 4, 2), 3, 2, 0.00, 240.00}
        }
    ),
    HighValueSales = Table.SelectRows(Sales, each [Amount] >= 300),
    WithNetPerUnit = Table.AddColumn(
        HighValueSales,
        "NetPerUnit",
        each [Amount] / [Quantity]
    ),
    GroupedByProduct = Table.Group(
        WithNetPerUnit,
        {"ProductID"},
        {
            {"OrderCount", each List.Count([SaleID]), Int64.Type},
            {"TotalAmount", each List.Sum([Amount]), Decimal.Type}
        }
    ),
    Sorted = Table.Sort(GroupedByProduct, {{"ProductID", Order.Ascending}})
in
    Sorted
