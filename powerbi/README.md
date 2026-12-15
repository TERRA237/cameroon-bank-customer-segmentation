# Power BI Dashboard - Retail Banking Customer Segments

Import `data/customers.csv`, `data/transactions.csv` and `data/customer_segments.csv` (created by the notebook) into Power BI Desktop.

## Data model

| Table | Type | Key |
|-------|------|-----|
| `Transactions` | Fact | `tx_id` |
| `Customers` | Dimension | `customer_id` (1-to-many with `Transactions`) |
| `Segments` | Dimension | `customer_id` (1-to-1 with `Customers`) |
| `Calendar` | Date | Related to `Transactions[tx_date]` |

## DAX measures

```dax
Transaction Value = SUM ( Transactions[amount_xaf] )

Transactions = COUNTROWS ( Transactions )

Active Customers = DISTINCTCOUNT ( Transactions[customer_id] )

Avg Ticket = DIVIDE ( [Transaction Value], [Transactions] )

Digital Share % =
DIVIDE (
    CALCULATE ( [Transactions], Transactions[channel] IN { "Mobile app", "Mobile money transfer" } ),
    [Transactions] )

Segment Value Share % =
DIVIDE ( [Transaction Value], CALCULATE ( [Transaction Value], REMOVEFILTERS ( Segments ) ) )

Dormant Customers =
CALCULATE ( COUNTROWS ( Segments ), Segments[segment] = "Dormant / at risk" )
```

## Report pages

1. **Overview:** KPI cards (Active Customers, Transaction Value, Digital Share %, Dormant Customers), customers and value by segment.
2. **Segment profile:** a matrix of segment × recency, frequency, average ticket and loan holding, plus a segment slicer.
3. **Geography:** a map of cities sized by customers and coloured by dominant segment.
4. **Channels:** value by channel and monthly trend for each segment.

See `reports/figures/dashboard_preview.png` for the layout.
