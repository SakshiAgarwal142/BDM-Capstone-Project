# Data-Driven Retail and Dealership: Smarter Inventory, Pricing and Credit Management

Business Data Management (BDM) Capstone Project, IIT Madras BS in Data Science and Applications.

> **Awarded Best Course Project for Business Data Management**, IIT Madras BS Degree Program (September 2025 term), and nominated for the Best Capstone Project Award.

![Best Course Project for Business Data Management certificate](recognition/best-course-project-certificate.png)

The project was also nominated by the course faculty for the Best Capstone Project Award. The nomination email is included below. The names and roll numbers of the other nominated students have been hidden out of respect for their privacy.

![Best Capstone Project Award nomination email](recognition/best-capstone-nomination-email.png)

The project was graded **S** with a course score of **90 / 100** (T3-2025 term).

![Business Data Management project course grade S, score 90 out of 100](recognition/course-grade.png)

All project stages (proposal, mid-term, final submission and viva) were approved and evaluated, and the capstone was completed with total marks 90 and grade S.

![BDM Capstone project portal showing all stages approved and viva evaluated, completed with total marks 90 and grade S](recognition/project-dashboard.png)

The underlying Business Data Management course was also completed with a total course score of **98 / 100** and grade **S** (T3-2024 term).

![Business Data Management course result: total course score 98 out of 100, grade S](recognition/bdm-course-grade.png)

This project is a data-driven diagnosis of a real retail and B2B dealership business, **S.S. Enterprises** in Latehar, Jharkhand. The owner runs the store largely on intuition and manual record-keeping, and the analysis turns roughly three months of his own ledgers into a clear picture of where the business is losing money and what to do about it.

## Business Context

S.S. Enterprises has strong sales but struggles with profitability because of three connected problems:

1. **Inefficient credit and cash flow** - a large share of sales are on credit (udhaar), and the money is slow to come back.
2. **Seasonal inventory and demand** - festive buying is based on guesswork, leading to overstocking and dead stock.
3. **Competitive pricing and customer retention** - a flat pricing rule and no view of which customers actually make money.

**Research question:** where is the business actually making and losing money, and which focused actions would improve cash flow and profit the most?

## Data

The analysis is built on over **3,400 transactions** collected directly from the owner across three separate ledgers:

- A daily **retail sales ledger** (B2C), about 2,799 records over three months.
- A multi-year **seasonal sales history** tied to festivals, about 331 records.
- A nine-month **B2B dealership ledger** of credit and sales to other shops, about 353 records.

The raw data was messy, as manual records usually are. It was cleaned and standardised in Excel and with Pandas, and new fields such as profit, profit margin and payment status were engineered so the analysis could go beyond revenue and ask where the business was truly profitable.

> **On confidentiality:** the raw transaction data, customer-level records, the Power BI files and analysis workbooks that embed that data, and the owner's signed consent documents are **not** included in this public repository. They were provided under a signed confidentiality agreement for exclusive academic use and remain the private property of S.S. Enterprises. This repository shares only the written analysis, aggregate charts and non-sensitive context.

## Methods

- **Seasonal demand forecasting** with a **SARIMA** time-series model, order (1,1,1) and seasonal order (1,1,1,12) for the annual festival cycle (statsmodels).
- **Customer segmentation and credit-risk assessment** using an RFM-inspired approach and a rule-based High / Medium / Low risk classification of dealership accounts.
- **Pareto and profitability analysis** (the 80/20 rule) applied across products, festivals and customers to find the few drivers behind most of the profit.

Tools: Python (Pandas, statsmodels, Matplotlib), Microsoft Excel, and Power BI for the dashboards.

![Seasonal demand forecast (SARIMA)](analysis/seasonal-demand-forecast.png)

## Key Findings

- **Dead stock of about ₹2,90,520** is locked in unsold seasonal inventory, with high-revenue festivals like Diwali among the biggest contributors.
- **Credit is dangerously concentrated.** About 40% of the ₹83,097 outstanding B2B balance sits with just five clients, and about 75% with ten, which makes recovery a focused, solvable problem.
- **The "Diwali Trap":** Diwali feels like the most important festival by volume, but at a 15.6% margin it is one of the least efficient, while Republic Day runs at 32.9%. Diwali revenue is also declining year over year as more profitable festivals grow.
- **A profitability illusion in retail:** the most frequent customers are not the most profitable. The top-value customer is worth about ₹55 per visit against roughly ₹8 per visit for the most frequent one, nearly seven times more.
- **A rigid pricing strategy:** most retail products carry an identical flat 15% cost-plus margin, leaving value on the table for popular, premium and niche items.

## Recommendations

- **Immediate (30 days):** run a targeted credit-recovery drive on the top five dealership debtors to free up cash quickly.
- **Strategic (one quarter):** rebalance the seasonal budget away from low-margin, high-waste Diwali stock towards higher-margin festivals such as Republic Day, Makar Sankranti and the rainy season; cut orders for the top dead-stock "profit killers."
- **Retail:** move to a two-tier, value-based customer strategy that nurtures high-value patrons, and replace the flat 15% rule with differentiated pricing on premium and in-demand products.

## Analysis

The dashboards and deeper analysis were built in Power BI and Excel on the owner's ledgers. Because those files embed customer-level records, this repository shares the analysis as aggregate charts instead, with no individual customer, client or dealer named.

**Seasonal demand and the "Diwali Trap"**

![Profit margin by festival](analysis/festival-profit-margin.png)

![Year-on-year festival revenue](analysis/festival-yoy-growth.png)

![Top dead-stock products](analysis/dead-stock-products.png)

**Credit and the dealership**

![Credit concentration and risk mix](analysis/credit-risk-overview.png)

![Dealership revenue by category](analysis/dealership-category-revenue.png)

**Retail profitability**

![Pareto analysis of product profit](analysis/pareto-product-profit.png)

![Retail value vs. visit frequency](analysis/retail-value-vs-frequency.png)

![Top retail products by profit](analysis/retail-top-products.png)

![Retail monthly sales forecast](analysis/sales-forecast.png)

## Repository Structure

```
reports/
  Stage1_Proposal_Report.pdf                 Project proposal
  Stage2_Midterm_Report.pdf                  Mid-term report
  Stage3_Final_Report.pdf                    Final report (full analysis and recommendations)
  A-BDM-Capstone-Project-Presentation.pptx   Project presentation deck
analysis/
  seasonal-demand-forecast.png               SARIMA seasonal demand forecast
  festival-profit-margin.png                 Profit margin by festival (the "Diwali Trap")
  festival-yoy-growth.png                    Year-on-year festival revenue
  dead-stock-products.png                    Top dead-stock products by locked-in value
  credit-risk-overview.png                   B2B credit concentration and risk mix
  dealership-category-revenue.png            Dealership revenue by product category
  pareto-product-profit.png                  Pareto (80/20) analysis of product profit
  retail-value-vs-frequency.png              Retail customer value vs. visit frequency
  retail-top-products.png                    Top retail products by profit
  sales-forecast.png                         Retail monthly sales forecast vs. history
  forecast_seasonal_demand.py                SARIMA seasonal-demand forecasting script
field-visit/                                 Photos from the on-site visit (shop, godown, stock, festive goods)
recognition/
  best-course-project-certificate.png        "Best Course Project for BDM" award certificate
  best-capstone-nomination-email.png         Best Capstone Project Award nomination email (other students' names hidden)
  course-grade.png                           Course result: Grade S, score 90/100 (T3-2025)
  project-dashboard.png                      Project portal: all stages approved, completed with marks 90 and grade S
  bdm-course-grade.png                       BDM course result: total course score 98/100, grade S (T3-2024)
```

### Reports

- [Proposal](reports/Stage1_Proposal_Report.pdf)
- [Mid-term report](reports/Stage2_Midterm_Report.pdf)
- [Final report](reports/Stage3_Final_Report.pdf)
- [Presentation deck](reports/A-BDM-Capstone-Project-Presentation.pptx)

### Supporting material

- [Analysis](analysis): the full set of aggregate charts (shown in the [Analysis](#analysis) section above) and the [SARIMA forecasting script](analysis/forecast_seasonal_demand.py)
- [Field-visit photos](field-visit) of the shop, godown, stock and festive goods
- Recognition: [Best Course Project certificate](recognition/best-course-project-certificate.png) and [Best Capstone Project Award nomination email](recognition/best-capstone-nomination-email.png)

## About

- Course: Business Data Management (BDM) Capstone Project
- Program: IIT Madras BS in Data Science and Applications
- Author: Sakshi Agarwal (Roll number 23f1001080)

The fieldwork was carried out under an IIT Madras project authorization and with the written consent of the proprietor of S.S. Enterprises. In line with that agreement, the business's raw data and private documents are kept confidential and are not published here.
