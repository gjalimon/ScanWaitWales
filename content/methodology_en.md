# How ScanWait Wales Works: Our Methodology

ScanWait Wales uses public diagnostic waiting-list data from **StatsWales** (compiled by Digital Health and Care Wales from health board records) to show typical waits, queue movement, and short-to-medium-range trends across NHS Wales hospitals and scan types. Because the official data is published as monthly snapshots grouped into weekly waiting bands rather than live individual patient appointments, we combine straightforward queue counting with established waiting-list and time-series methods, plus practical safeguards when numbers are small or data has reporting gaps.

---

## 1. How We Work Out the Typical Wait

To find the typical (median) wait for a specific scan at your chosen hospital, we do the following:

- We add up all the patients currently waiting for that specific scan to get the total list size.
- We find the exact halfway point (50%) of that patient queue.
- We count up through the weekly waiting bands until we pass that halfway point.
- To give you a safe and conservative estimate, we report the upper end of that weekly band.
- If the halfway point lands in the highest band (40 weeks and over), we simply report it as 40 weeks.

This method is referred to as a Cumulative Frequency Distribution. It is a simple and robust way to estimate wait times and is commonly used within healthcare. Its limitations lie in the fact that it is based on current trends rather than future predictions.

* **Reference link (Cumulative Frequency Distribution in healthcare waiting times):** [NIHR Health Services and Delivery Research, Cumulative frequency distribution in healthcare/NHS analysis](https://www.journalslibrary.nihr.ac.uk/hsdr/HSDR07010)

---

## 2. How We Work Out Predicted Waits and Queue Trends

To estimate where waiting times and queues may head next rather than only showing the latest snapshot, we do the following:

- We treat each weekly waiting band (from 0–1 week up to 40+ weeks) like a bucket holding patients, and compare monthly snapshots where patients move forward roughly four weeks per month.
- We check how many patients stay in the queue from one month to the next versus how many leave (through completed scans or removals) to get a retention rate and a clearance/outflow rate.
- When a queue has enough patients (at least 30 waiting), we use recent retention rates across weekly bands to project next month's patient buckets, then find the new 50% halfway point (median) and report the upper end of that band (capped at 40 weeks).
- When a queue is smaller (under 30 waiting), small headcount changes can cause big swings, so we fall back to a weighted moving average plus recent monthly wait changes instead.
- We compare the projected wait against the current typical wait to label the queue trend as falling, stable, or rising, and we also account for calendar-month patterns (with smoothing and limits) when projecting across 1 to 6 months.

This approach uses stock-and-flow (compartmental) queue tracking alongside calendar seasonality and small-queue safeguards. Its limitations lie in relying on past monthly snapshots and current patterns rather than predicting sudden operational changes like scanner downtime, extra clinics, or sudden referral surges. In addition, our prediction methodologies have relatively sparse data to work with because the published dataset series is fairly new, with the earliest data point in August 2024 and first publication in October 2025. Treat our current predictions as a general guide rather than a guaranteed outcome.

* **Reference links (Compartmental / stock-and-flow waiting list & patient-flow modelling):** [Wood & Worthington (2025), Health Care Management Science (via PubMed)](https://pubmed.ncbi.nlm.nih.gov/40358652/) and [Mohiuddin et al. (2017), BMJ Open](https://doi.org/10.1136/bmjopen-2016-015007)
* **Reference link (Multiplicative seasonal decomposition):** [Hyndman & Athanasopoulos, Forecasting: Principles and Practice, Time Series Decomposition](https://otexts.com/fpp3/decomposition.html)
* **Reference link (Empirical Bayes shrinkage for noisy/small-sample health rates):** [Zhao, Lee, & Barnes (2010), International Journal of Environmental Research and Public Health](https://doi.org/10.3390/ijerph7020380)

---

## 3. How We Verify Hospital and Scanner Lists

To make sure users only see confirmed scanning services rather than administrative labels or "ghost" equipment mappings, we do the following:

- We submit Freedom of Information (FOI) requests to every health board in Wales because a unified national dataset of active scanner availability does not exist in Wales.
- We cross-check site-level waiting-list records against those verified FOI scanner responses to confirm which scan types are genuinely delivered at each hospital.
- We filter out non-physical administrative groupings and unconfirmed hospital-and-scan combinations before publishing any current wait times or forecasts.

This meticulous process ensures every hospital and scan shown on ScanWait Wales reflects real on-site equipment. Its limitations lie in relying on periodic FOI responses, meaning newly installed or temporarily relocated scanners may take time to appear until the next verification cycle.