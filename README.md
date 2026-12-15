# Bank Customer Segmentation - Cameroon

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white) ![scikit-learn](https://img.shields.io/badge/scikit--learn-F7931E?logo=scikit-learn&logoColor=white) ![SQL](https://img.shields.io/badge/SQL-SQLite-003B57?logo=sqlite&logoColor=white) ![Power BI](https://img.shields.io/badge/Power%20BI-F2C811?logo=powerbi&logoColor=black) ![Automation](https://img.shields.io/badge/Automation-SMS%20campaigns-25D366)

Segmenting 2,000 retail banking customers in 8 Cameroonian cities with RFM analysis and K-Means clustering, then turning each segment into a targeted campaign.

> **Business question:** Who are our customers, and which groups should marketing target to grow deposits, sell loans and win back dormant accounts?

![Dashboard preview](reports/figures/dashboard_preview.png)

---

## The Five Segments

| Segment | Customers | Share of value | Profile | Action |
|---------|----------:|---------------:|---------|--------|
| **Business & SME** | 207 | 70.3% | ~178 transactions in 6 months, average ticket ~773,000 XAF | Relationship manager, POS terminals, payroll |
| **Active traders** | 491 | 22.7% | Very frequent, 75% digital | Working-capital loans, merchant QR payments |
| **Salaried everyday** | 683 | 4.8% | Regular small payments, 37% hold a loan | Salary advance and savings in the app |
| **Remittance receivers** | 219 | 2.1% | Few but large inflows (~215,000 XAF) | Goal savings and housing loans |
| **Dormant / at risk** | 400 | 0.1% | No activity for ~5 months | SMS win-back with a fee waiver |

**Key insight:** 10% of customers (Business & SME) generate 70% of transaction value, while 1 in 5 customers is dormant.

![Segments](reports/figures/segments_pca.png)

![Segment value](reports/figures/segment_value.png)

## What's Inside

| Folder | Contents |
|--------|----------|
| `notebooks/` | `customer_segmentation.ipynb`: RFM features, choosing k (elbow + silhouette), K-Means, segment profiles, city mix |
| `sql/` | Schema and 5 queries: RFM table, NTILE scoring, channel mix, win-back list, month-on-month growth |
| `powerbi/` | Data model, DAX measures (Digital Share %, Segment Value Share %) and page layout |
| `automation/` | `campaign_lists.py`: one campaign CSV per segment with SMS text in English and French |
| `src/` | `make_data.py` (data simulator) and `viz.py` (dashboard preview) |

## Methods

1. Built recency, frequency, monetary value, average ticket and digital-channel share for each customer.
2. Log-transformed the skewed features and standardised them.
3. Picked the number of clusters with the elbow method and silhouette score, keeping 4–6 so each segment is actionable.
4. Named each cluster from its profile and mapped it to a marketing action.

## Automation

```bash
python automation/campaign_lists.py
```

Writes one CSV per segment to `output/campaigns/`, ready to import into a CRM or bulk-SMS platform. Each message is provided in English and French.

## How to Run

```bash
git clone https://github.com/TERRA237/cameroon-bank-customer-segmentation.git
cd cameroon-bank-customer-segmentation
pip install -r requirements.txt
python src/make_data.py
jupyter notebook notebooks/customer_segmentation.ipynb
```

## About the Data

The data is **simulated**. `src/make_data.py` generates customers and transactions from typical Cameroonian retail banking behaviour: traders, salaried workers, SMEs, diaspora remittance receivers and dormant accounts. It does not represent any real bank.

## Author

**Mbur Terence L.** - Data Analyst / Data Scientist | Python, Power BI, SQL | Applied AI & Automation
[GitHub @TERRA237](https://github.com/TERRA237)
