# International airline demand and seasonality
**Ali Momin · Week 6 | Data Analytics**

## Overview and problem statement
How should airlines plan capacity when the busiest months grow faster than the quietest ones? I compared 12 years of international traffic to measure the size and timing of seasonal peaks.

## Dataset and cleaning
[R AirPassengers](https://stat.ethz.ch/R-manual/R-devel/library/datasets/html/AirPassengers.html) records monthly international airline passengers in thousands from January 1949 through December 1960. Source credit goes to Box, Jenkins and Reinsel (1994), via the [Rdatasets CSV](https://raw.githubusercontent.com/vincentarelbundock/Rdatasets/master/csv/datasets/AirPassengers.csv).

I checked all 144 month keys and found no duplicates, missing months, missing values or nonpositive counts. I converted decimal years to month starts and passenger counts to people. The first 12 prior-year values remain blank because 1948 is outside the sample.

## Tools and reproduction
Run the following commands from the project directory with Python 3.12. The analysis reads raw.csv locally and writes Demand.csv, annual.csv and five PNG files in charts/. The GitHub web upload stores the chart copies at the repository root.

```sh
python3 -m pip install pandas==2.2.3 matplotlib==3.10.9
python3 analysis.py
```

## Exploratory data analysis
The median month had 265,500 passengers. The mean was 280,299 and the sample standard deviation was 119,966. No observation exceeded the 1.5 IQR fences. Pearson correlation with month index was 0.924. Correlation with the same month one year earlier was 0.991. Growth over time contributes to both relationships.

## Visualizations
[Annual volume](chart1.png) · [Growth](chart2.png) · [Month averages](chart3.png) · [Seasonal range](chart4.png) · [1949 versus 1960](chart5.png)

## Power BI dashboard
[Open the interactive report](https://app.powerbi.com/groups/e10186fa-7d9c-46d4-b32b-37486b4030b8/reports/a06db1ad-e08d-4a4c-aa44-a57aa6624681/8d88f005b7b018161dd6?experience=power-bi) with workspace access.

If the link does not open, use Airline_Demand.pbix in the GitHub repository.

Use Year and Quarter to filter three KPI cards, a line chart, donut, clustered columns and annual table. Select 1960 to compare 5,714,000 passengers with 5,140,000 in 1959. Add Q3 to see 1,736,000 passengers and a gain of 166,000. Reset both filters for the full history.

![Power BI report](dashboard.jpg)

## Key insights
1. Annual volume rose from 1.520 million to 5.714 million, or 12.8% compound growth.
2. Growth peaked at 21.84% in 1951 and fell to 3.42% in 1958.
3. July or August was the busiest month every year. Both tied in 1949–1951.
4. November averaged 232,833 passengers, about 118,500 below July.
5. The annual peak-to-low gap widened from 44,000 to 232,000 passengers.
6. Q3 accounted for 29.87% of traffic, compared with 22.21% in Q1.

## Recommendations and conclusion
Review summer bookings before adding aircraft or crew. Compare load factors and revenue per flight to verify that extra capacity pays for itself. Test November maintenance on low-demand routes and monitor displaced bookings. Monthly planning captures the widening seasonal gap. Current route data is essential before acting on this historical case study.

## Reproduce the dashboard checks
Run python3 verify.py to check the 144 months and total traffic.
Open Airline_Demand.pbix and compare the table with these totals.

| Year | Quarter | Passengers | Net change |
|---|---|---:|---:|
| All | All | 40,363,000 | 4,194,000 |
| 1960 | All | 5,714,000 | 574,000 |
| 1960 | Q3 | 1,736,000 | 166,000 |

Net change excludes 1949 because there is no 1948 baseline.
