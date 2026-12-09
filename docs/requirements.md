# Blinkit Delivery SLA Diagnostic
## Part A — Requirements & KPI Definition

**Project:** Blinkit Delivery SLA Diagnostic  
**Cities:** Mumbai and Bengaluru  
**Analysis period:** 5 October 2026 – 1 November 2026  
**Data status:** Simulated data created for this academic exercise.

---

## 1. Stakeholder Grid

| Stakeholder | Interest | Influence | Quadrant | Action |
|---|---|---|---|---|
| Regional Operations Director | Cares a lot | Can change, approve or block the work | Manage Closely | Review findings weekly and approve operational decisions. |
| Dark-Store Managers | Cares a lot | Can change the work | Manage Closely | Share cluster-level problems and implement staffing changes. |
| Rider Fleet Lead | Cares a lot | Can change the work | Manage Closely | Use findings to allocate riders to high-delay clusters. |
| Data and Analytics Team | Cares a lot | Can change the work | Manage Closely | Validate delivery data, timestamps and KPI calculations. |
| Finance Team | Cares less | Can approve or block the work | Keep Satisfied | Provide staffing and rider-cost guidance when needed. |
| Category Team | Cares a lot | Cannot change or approve the work | Keep Informed | Review category-level delivery performance. |
| Customer Support Team | Cares less | Cannot change or approve the work | Monitor | Share relevant customer complaint trends when requested. |

**Official number owners:** The Data and Analytics Team owns the official delivery-data extracts and calculated compliance figures for this exercise. Dark-Store Operations validates operational delivery records and store-level exceptions. The KPI must reconcile with the official delivered-order and delivery-time records.

---

## 2. Questions and Playback

### Rewritten open-ended questions

**Question 1:** What information would help you identify where delivery performance is deteriorating, and how would you prefer to use that information?

Why the original was poor: Asking whether the director wants a bar chart or line chart focuses on presentation before understanding the business problem.

**Question 2:** How quickly do you need delivery performance information to make staffing and operational decisions?

Why the original was poor: Asking whether the dashboard should be real-time assumes a solution instead of understanding the decision frequency.

**Question 3:** What information about delayed orders would help you identify the reasons for poor performance and decide what action to take?

Why the original was poor: Asking whether every late order should be listed focuses on a large data output instead of the insight required.

### Playback

The director initially requested a real-time dashboard showing every late order across all stores. However, after understanding her actual business problem, the main requirement is to identify which dark-store clusters and operating hours are consistently missing the 10-minute delivery promise. She needs weekly performance information to make targeted decisions about rider allocation, staffing and new-customer promotions. I will therefore build a weekly diagnostic dashboard showing delivery compliance by city, cluster, hour band and product category, supported by statistical analysis and a clear operational report.

---

## 3. Ask → Need → Build

| What the director asked | What she actually needs | What I will build |
|---|---|---|
| A real-time dashboard | Weekly information for operational decisions | A weekly SLA dashboard |
| Every late order across all stores | Identification of the worst-performing clusters | Cluster-level compliance analysis |
| One overall city compliance figure | Performance differences across operating hours | Hour-band segmentation |
| Better delivery performance | Evidence for targeted rider allocation | Ranked bottleneck analysis |
| Visibility of delayed orders | Understanding which product categories have lower compliance | Category-level analysis |

### Need Statement

The Regional Operations Director needs to identify underperforming dark-store clusters and operating hours every week so that she can allocate riders and staff effectively and achieve at least 80% delivery compliance.

---

## 4. KPI Definition

| Field | Definition |
|---|---|
| Name | Sub-10-Minute Compliance |
| Definition | Percentage of delivered orders completed within or exactly at 10 minutes. |
| Question answered | What percentage of delivered orders meet the 10-minute delivery promise? |
| Formula | (Number of delivered orders where delivery_minutes <= 10 / Total delivered orders) × 100 |
| Counted on | Delivered orders only. Cancelled orders are excluded because they have no delivery time. |
| Date used | order_date |
| Cut by | City, cluster, hour band, product category and reporting period. |
| Target | At least 80% compliance in every cluster and every hour band. |
| Deadline | End of the next quarter. |
| Starting point | Pending Part B Task 3(a). To be completed using the overall SQL compliance result. |
| Owner | Regional Operations Director |
| Source | orders table in blinkit_sla.db |

### SLA Boundary Note

The SLA rule uses delivery_minutes <= 10, meaning an order delivered in exactly 10 minutes is considered on time. Using delivery_minutes < 10 would exclude orders delivered in exactly 10 minutes and produce a lower compliance figure.

The final boundary comparison will be completed after Part B Task 3(a), using both overall SQL results. The official KPI will use the <= 10 definition.

---

## 5. Decision Log

| Date | Decision | Roles agreeing | Why it matters |
|---|---|---|---|
| 2 December 2026 | Use delivery_minutes <= 10 as the official SLA rule. | Regional Operations Director and Data Analyst (exercise assumptions). | Ensures that orders delivered in exactly 10 minutes count as on time. |
| 2 December 2026 | Exclude cancelled orders from the compliance denominator. | Regional Operations Director and Data Analyst (exercise assumptions). | Cancelled orders have no delivery time and should not distort delivery compliance. |
| 2 December 2026 | Use weekly reporting instead of real-time monitoring. | Regional Operations Director and Operations Team (exercise assumptions). | Matches the director's actual decision-making frequency. |

---

## 6. Out of Scope

1. **Real-time dashboard refresh:** Not included because the director has confirmed that weekly reporting is sufficient.
2. **Individual customer tracking:** Not required because the business decision concerns cluster-level performance rather than individual customers.
3. **Live rider GPS tracking:** Not included because the exercise dataset does not contain GPS or rider-location information.
4. **Actual rider recruitment or staffing changes:** The project will provide recommendations, but implementation is outside the analytical scope.

---

## 7. Starting Point — To Be Completed After Part B

Overall Sub-10-Minute Compliance: Pending SQL calculation.

The starting point must be taken directly from the overall compliance result in Part B Task 3(a). It must not be manually estimated or replaced with a different calculation.