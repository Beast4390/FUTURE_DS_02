# Customer Retention & Churn Analysis

## Project Overview

This project analyzes customer subscription data to identify churn patterns, retention drivers, and customer lifetime trends. The objective is to help businesses understand why customers leave and develop strategies to improve customer retention.

## Objectives

* Analyze customer churn behavior
* Identify retention drivers
* Study customer lifetime trends
* Perform customer segmentation
* Generate actionable business recommendations
* Build an interactive Power BI dashboard

---

## Dataset

**Dataset:** Telco Customer Churn Dataset

The dataset contains customer demographics, subscription information, payment methods, contract types, and churn status.

### Features Used

* Customer ID
* Gender
* Senior Citizen
* Internet Service
* Contract Type
* Payment Method
* Monthly Charges
* Total Charges
* Tenure
* Churn

---

## Tools & Technologies

* Python
* Pandas
* NumPy
* Matplotlib
* Seaborn
* Power BI
* GitHub

---

## Project Structure

```text
Customer-Retention-Churn-Analysis/
│
├── data/
│   └── WA_Fn-UseC_-Telco-Customer-Churn.csv
│
├── images/
│   ├── churn_distribution.png
│   ├── contract_vs_churn.png
│   ├── monthlycharges_vs_churn.png
│   ├── paymentmethod_vs_churn.png
│   └── tenure_vs_churn.png
│
├── dashboard/
│   └── powerbi_dashboard.pbix
│
├── churn_analysis.py
├── requirements.txt
└── README.md
```

---

## Exploratory Data Analysis

The following analyses were performed:

* Churn Distribution Analysis
* Contract Type vs Churn Analysis
* Payment Method vs Churn Analysis
* Monthly Charges vs Churn Analysis
* Tenure vs Churn Analysis
* Customer Lifetime Value (CLV) Estimation

---

## Key Findings

### Overall Churn Rate

* Churn Rate: **26.54%**
* Retention Rate: **73.46%**

### Contract Analysis

* Month-to-Month customers showed the highest churn rate.
* Two-Year contract customers showed the strongest retention.

### Payment Method Analysis

* Electronic Check customers had the highest churn rate.
* Customers using automatic payment methods showed better retention.

### Customer Lifetime Analysis

* Average Tenure: **32.37 Months**
* Average Monthly Charges: **64.76**
* Estimated Customer Lifetime Value (CLV): **2096.41**

---

## Business Recommendations

1. Encourage customers to switch to long-term contracts.
2. Provide loyalty rewards and retention offers.
3. Improve onboarding experience for new customers.
4. Promote automatic payment methods.
5. Identify high-risk customers through churn indicators.

---

## Power BI Dashboard

The Power BI dashboard includes:

* Total Customers KPI
* Churn Distribution
* Contract Type vs Churn
* Payment Method vs Churn
* Gender Filter
* Internet Service Filter

---

## Dashboard Preview

Add your dashboard screenshot here after exporting it.

```markdown
![Dashboard](images/powerbi_dashboard.png)
```

---

## Visualizations

```markdown
![Contract vs Churn](images/contract_vs_churn.png)

![Payment Method vs Churn](images/paymentmethod_vs_churn.png)

![Monthly Charges vs Churn](images/monthlycharges_vs_churn.png)

![Tenure vs Churn](images/tenure_vs_churn.png)

![Churn Distribution](images/churn_distribution.png)
```

---

## Results

The analysis revealed that contract type, payment method, and customer tenure are major factors influencing customer churn. Long-term contract customers are significantly more likely to stay, while month-to-month customers are at the highest risk of leaving.

---

## Author

Nikhil Gembali

LinkedIn: https://www.linkedin.com/in/nikhil-gembali/

GitHub: https://github.com/Beast4390
