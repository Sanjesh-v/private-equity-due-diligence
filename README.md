# Private Equity Due Diligence for Quick Commerce Acquisition

## Overview

This project simulates a real-world **Private Equity Commercial Due Diligence engagement** conducted for the acquisition of a fast-growing quick-commerce logistics company. The objective was to evaluate the attractiveness of a ₹500 Cr acquisition opportunity by assessing market potential, financial performance, competitive positioning, valuation, and investment returns.

Using Python for financial modeling and Power BI for executive reporting, the project replicates the analytical workflow commonly used by private equity firms, investment teams, and management consulting firms during acquisition assessments.

---

## Business Problem

A private equity firm, **Atlas Capital Partners**, is evaluating the acquisition of **FreshKart Logistics**, a mid-sized quick-commerce company operating in a rapidly expanding last-mile delivery market.

Before proceeding with the acquisition, the investment team must determine:

- Is the industry attractive enough for investment?
- Is the target company outperforming the market?
- Does the company possess a sustainable competitive position?
- What is the fair enterprise value of the business?
- What investment returns can be expected over a five-year holding period?
- Should the acquisition be approved?

---

## Objectives

- Evaluate market attractiveness and industry growth.
- Analyze historical financial performance.
- Benchmark competitors using key operating metrics.
- Estimate enterprise valuation using EBITDA multiples.
- Calculate expected investment returns through MOIC and IRR.
- Develop an executive-level dashboard for investment committee review.
- Generate a data-driven acquisition recommendation.

---

## Project Architecture

```text
private-equity-due-diligence/

│
├── data/
│   ├── company_financials.csv
│   ├── industry_data.csv
│   └── competitors.csv
│
├── notebooks/
│   └── due_diligence_analysis.ipynb
│
├── dashboard/
│   └── PE_Due_Diligence.pbix
│
├── reports/
│
├── src/
│   ├── __init__.py
│   ├── financial_analysis.py
│   ├── market_analysis.py
│   └── valuation.py
│
├── README.md
├── requirements.txt
└── .gitignore
```

---

## Dataset Description

### Company Financials

Historical operating and financial performance of FreshKart Logistics.

| Year | Revenue (Cr) | EBITDA (Cr) | Customers (M) | Orders (M) |
|--------|--------|--------|--------|--------|
| 2021 | 150 | 15 | 0.8 | 6 |
| 2022 | 210 | 24 | 1.1 | 8 |
| 2023 | 295 | 38 | 1.5 | 11 |
| 2024 | 420 | 63 | 2.1 | 15 |
| 2025 | 570 | 92 | 2.8 | 20 |

---

### Industry Data

Quick-commerce market growth data.

| Year | Industry Size (Cr) |
|--------|--------|
| 2021 | 2500 |
| 2022 | 3200 |
| 2023 | 4100 |
| 2024 | 5300 |
| 2025 | 6900 |

---

### Competitor Benchmarking

Industry peer comparison dataset.

| Company | Revenue (Cr) | Market Share | EBITDA Margin |
|----------|----------|----------|----------|
| FreshKart | 570 | 12% | 16% |
| Competitor A | 900 | 18% | 18% |
| Competitor B | 700 | 15% | 14% |
| Competitor C | 480 | 10% | 12% |

---

# Methodology

## 1. Financial Due Diligence

Performed historical trend analysis to assess operational and financial performance.

### Metrics Evaluated

- Revenue Growth
- EBITDA Growth
- EBITDA Margin
- Revenue CAGR
- Revenue per Customer
- Orders per Customer

### Key Findings

- Revenue increased from ₹150 Cr to ₹570 Cr.
- Revenue CAGR reached approximately 39.6%.
- EBITDA expanded from ₹15 Cr to ₹92 Cr.
- Profitability improved consistently across the analysis period.

---

## 2. Market Attractiveness Assessment

Evaluated the growth potential of the quick-commerce industry.

### Metrics Evaluated

- Industry Size Growth
- Industry CAGR
- Market Expansion Trends

### Key Findings

- Industry expanded from ₹2,500 Cr to ₹6,900 Cr.
- Industry CAGR reached approximately 28.9%.
- Strong demand fundamentals support long-term growth potential.

---

## 3. Competitive Benchmarking

Benchmarked FreshKart against major industry competitors.

### Metrics Evaluated

- Revenue
- Market Share
- EBITDA Margin

### Key Findings

- FreshKart ranked among leading market participants.
- Demonstrated competitive profitability.
- Maintained meaningful market share within a fragmented industry.

---

## 4. Valuation Analysis

Applied an EBITDA multiple valuation framework commonly used in private equity transactions.

### Valuation Approach

Enterprise Value = EBITDA × EBITDA Multiple

Assumptions:

- Latest EBITDA = ₹92 Cr
- EBITDA Multiple = 12x

### Result

Enterprise Value = ₹1,104 Cr

---

## 5. Investment Return Analysis

Estimated investment performance over a five-year holding period.

### Entry Assumptions

- Acquisition Price = ₹500 Cr
- Holding Period = 5 Years

### Return Metrics

#### MOIC

Money-on-Invested-Capital measures total value created relative to invested capital.

Result:

```text
MOIC = 2.21x
```

#### IRR

Internal Rate of Return measures annualized investment performance.

Result:

```text
IRR = 17.14%
```

---

## Investment Recommendation Framework

Decision Logic:

```python
if IRR >= 15:
    recommendation = "ACQUIRE"
else:
    recommendation = "DO NOT ACQUIRE"
```

### Outcome

```text
Recommendation: ACQUIRE
```

The projected return profile exceeds the assumed private equity hurdle rate of 15%, supporting acquisition approval.

---

# Power BI Dashboard

The project includes a multi-page executive dashboard designed for investment committee review.

---

## Page 1 – Executive Summary

### KPIs

- Latest Revenue
- Latest EBITDA
- Revenue CAGR
- Industry CAGR
- MOIC
- IRR

### Purpose

Provide a high-level investment overview and recommendation.

---

## Page 2 – Financial Performance

### Visuals

- Revenue Trend
- EBITDA Trend
- EBITDA Margin Trend

### Purpose

Evaluate historical financial performance and profitability improvements.

---

## Page 3 – Market Attractiveness

### Visuals

- Industry Growth Trend
- Market Expansion Analysis
- Industry CAGR

### Purpose

Assess market attractiveness and long-term growth potential.

---

## Page 4 – Competitive Benchmarking

### Visuals

- Revenue Comparison
- Market Share Comparison
- EBITDA Margin Comparison

### Purpose

Compare FreshKart's performance against industry peers.

---

## Page 5 – Investment Committee Recommendation

### Visuals

- Entry vs Exit Valuation
- MOIC
- IRR
- Final Recommendation

### Purpose

Support acquisition decision-making through investment return analysis.

---

# Technologies Used

### Programming & Analysis

- Python
- Pandas
- NumPy
- Jupyter Notebook

### Visualization

- Power BI Desktop
- Matplotlib

### Version Control

- Git
- GitHub

---

# Business Impact

This project demonstrates the analytical process followed during private equity commercial due diligence engagements by integrating:

- Market attractiveness assessment
- Financial statement analysis
- Competitive intelligence
- Valuation modeling
- Investment return estimation
- Executive dashboard reporting

The framework can be extended to evaluate acquisition opportunities across retail, logistics, technology, healthcare, and consumer sectors.

---

# Key Results

| Metric | Value |
|----------|----------|
| Revenue CAGR | 39.6% |
| Industry CAGR | 28.9% |
| Enterprise Value | ₹1,104 Cr |
| Entry Value | ₹500 Cr |
| MOIC | 2.21x |
| IRR | 17.14% |
| Recommendation | ACQUIRE |

---

# Resume Highlights

- Conducted commercial due diligence on a ₹500 Cr quick-commerce acquisition target using financial, market, and competitive analyses.
- Built valuation and investment return models estimating enterprise value, MOIC, and IRR to support acquisition decisions.
- Assessed market attractiveness through industry growth analysis and competitive benchmarking frameworks.
- Developed an executive Power BI dashboard for investment committee review and strategic decision-making.

---

## Author

**V Sanjesh**

Business Analytics | Consulting | Strategy | Data Analytics | Private Equity Research