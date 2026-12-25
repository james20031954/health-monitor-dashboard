# Health Monitor Dashboard, 2025–2026 (Simulated Data)

![Dashboard](Dashboard.jpg)

I simulated 6,000 patient visits in Python, loaded them into MySQL, explored them with SQL and built a star-schema dashboard in Power BI.

## Aim
To turn patient visit records into clear insights on illness patterns and waiting times.

## Objectives
- Identify the most common illnesses
- Show how malaria changes across the months
- Measure waiting times and compare facilities
- Describe visits by age group
- Present the results in a Power BI dashboard

**Tools:** Python, MySQL, SQL, Power BI

## The problem
Health facilities need to know which illnesses to prepare for, when demand rises and whether patients wait too long, so they can plan staff and supplies.

## Method
1. **Python:** simulated 6,000 patient visits and saved them as a CSV file.
2. **Python and MySQL:** loaded the file into a database and confirmed all 6,000 rows arrived.
3. **SQL:** counted visits by illness, month and age group, and averaged waiting time by facility.
4. **Power BI:** linked one fact table to four dimension tables (a star schema), created measures and built the charts.

## Findings report

### Malaria was 26.7% of all visits, the most common illness
- **Why it matters:** Shows which illness needs the most test kits and medicine
- **How I found it:** Counted visits per diagnosis; divided malaria visits by all visits
- **Chart used:** Bar chart and card: bars rank the illnesses clearly

### Malaria rose to about 37% of visits from June to September
- **Why it matters:** Stock and staff should be ready before June
- **How I found it:** Calculated malaria share for each month
- **Chart used:** Column chart: shows the change from January to December

### Average waiting time was 62.9 minutes
- **Why it matters:** Gives a starting point to measure improvement
- **How I found it:** Averaged wait_minutes; compared facilities
- **Chart used:** Card for the average, column chart for facilities

### 52.6% of patients waited more than an hour
- **Why it matters:** An average hides how many people wait too long
- **How I found it:** Divided visits over 60 minutes by all visits
- **Chart used:** Card: one headline figure

## Recommendations
- Stock malaria tests and medicine before June.
- Review patient flow to reduce waits over one hour, then measure again.

The data is simulated and the seasonal pattern was built into it. These results demonstrate the method; the recommendations show how real results could be used.
