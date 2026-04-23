<!-- # Luxury Housing Sales Analysis — Bengaluru -->


 <!-- Dataset Description -->

The raw dataset (`Luxury_Housing_Bangalore.csv`) contains luxury housing transaction records across Bengaluru.


<!-- #Step 1 — Python: Data Cleaning & Feature Engineering -->

Script: `elt.py`

<!-- *Data Loading -->
- Loaded raw CSV using `pandas.read_csv()`.

- Used `float32` instead of `float64` to reduce RAM usage by 50% for 1 lakh rows

<!-- Data Cleaning -->
- Removed leading/trailing whitespace from all text columns using `.str.strip()`
- Normalized text to Title Case for `Micro_Market`, `Possession_Status`, `Sales_Channel`, `NRI_Buyer`
- Cleaned `Ticket_Price_Cr` column — removed ₹ symbols, "Cr" text, commas → converted to float
- Filled missing numeric values with median(more reliable than mean for skewed data)
- Filled missing text values with `"Unknown"`
- Removed duplicate rows

<!-- Feature Engineering — New Columns Created -->

 `Price_per_Sqft` = (Ticket_Price_Cr × 1,00,00,000) ÷ Unit_Size_Sqft 
 `Booking_Flag` = 1 if Booked, 0 if Not Booked.
 `Quarter_Number` = Extracted from Purchase_Quarter date . It sorts quarters numerically (1, 2, 3, 4) |
`Year`= Extracted from Purchase_Quarter date. It track year-wise trends
 `Quarter_Label` | Q1-2024, Q2-2024 format | Human-readable quarter labels for charts .

Output:`Luxury_Housing_Cleaned.csv` — 1,00,000 rows × 23 columns

---

<!-- ##Step 2 — SQL: Data Warehousing -->

Script:`data_load.py`  
Database: MySQL Community Server 9.6  
Database Name: `luxury_housing`  
able Name:`housing_sales`

<!--  Database Schema -->

```sql
CREATE TABLE housing_sales (
    Property_ID       VARCHAR(20),
    Micro_Market      VARCHAR(100),
    Project_Name      VARCHAR(100),
    Developer_Name    VARCHAR(100),
    Unit_Size_Sqft    FLOAT,
    Configuration     VARCHAR(20),
    Ticket_Price_Cr   FLOAT,
    Transaction_Type  VARCHAR(50),
    Buyer_Type        VARCHAR(50),
    Purchase_Quarter  DATE,
    Connectivity_Score FLOAT,
    Amenity_Score     FLOAT,
    Possession_Status VARCHAR(50),
    Sales_Channel     VARCHAR(50),
    NRI_Buyer         VARCHAR(10),
    Locality_Infra_Score FLOAT,
    Avg_Traffic_Time_Min FLOAT,
    Buyer_Comments    TEXT,
    Price_per_Sqft    FLOAT,
    Booking_Flag      INT,
    Quarter_Number    INT,
    Year              INT,
    Quarter_Label     VARCHAR(20)
);
```

### How Data Was Loaded

```python
# Python connected to MySQL using SQLAlchemy
engine = create_engine("mysql+pymysql://root:@localhost/luxury_housing")

# Loaded in chunks of 1000 rows to save memory
df.to_sql(name='housing_sales', con=engine,
          if_exists='replace', index=False, chunksize=1000)
```

### SQL Validation Queries


<!-- 1: Confirm total records -->
select count(*) as Total_Records 
from housing_sales;
<!-- Result: 1,00,000 -->

<!-- 2: Booking status split -->
select Booking_Flag,
count(*) as Count
from housing_sales 
group by Booking_Flag;
<!-- -- Result: Booked=50,013 | Not Booked=49,987 -->

<!-- 3: Average price per developer -->
select Developer_Name,
round(avgG(Price_per_Sqft), 2) as Avg_Price_Cr
from housing_sales
group by Developer_Name
order by Avg_Price_Cr DESC;
<!-- -- Result: L&T Realty leads at ₹23,117/sqft -->
```

<!-- QL Analysis Queries (mapped to Tableau charts) -->

<!-- ```sql -->

-- 1. To know the areas having more bookings using micro markets
-- select Micro_Market,
-- count(*) as total_bookings
-- from housing_sales
-- where Booking_Flag = 1
-- group by Micro_Market
-- order by total_bookings desc
-- limit 10;

-- 2. To know the areas having less bookings using micro markets
-- select Micro_Market,
-- count(*) as total_bookings
-- from housing_sales
-- where Booking_Flag = 1
-- group by Micro_Market
-- order by total_bookings asc
-- limit 10;

-- 3. To find the aveerage amenity score to booking rate-> to check whether the better score lead to more bookings
--  select 
-- round(Amenity_Score,0) as rounded_score,
-- count(*) as total_properties,
-- sum(Booking_Flag) as total_bookings,
-- round(sum(Booking_Flag)*100.0/count(*),2) as booking_rate
-- from housing_sales
-- group by round(Amenity_Score,0)
-- order by rounded_score;

-- 4.to know which sales channel converts best
-- select Sales_Channel,
-- count(*) as Total,
-- sum(Booking_Flag) AS Booked,
-- round(sum(Booking_Flag) * 100.0 / count(*), 2) as conversion_rate
-- from housing_sales
-- group by Sales_Channel
-- ORDER BY conversion_rate DESC;

-- 5.How do bookings trend across quarters?
-- select Quarter_Label,
-- count(*) as Total_Properties,
-- sum(Booking_Flag) as Total_Booked,
-- round(AVG(Ticket_Price_Cr), 2) as Avg_Price_Cr
-- from housing_sales
-- group by Quarter_Label, Quarter_Number, year
-- order by year, Quarter_Number;

-- 6. Possession status vs buyer type
-- select  
-- Possession_Status,
-- Buyer_Type,
-- count(*) as Total_Properties,
-- sum(Booking_Flag) as Total_Booked,
-- round(sum(Booking_Flag) * 100.0 / COUNT(*), 2) as Booking_rate
-- from housing_sales
-- group by Possession_Status, Buyer_Type
-- order by Possession_Status, Booking_rate DESC; 

-- 7.Geographical concentration
-- select 
-- Micro_Market,
-- count(distinct Project_Name) as Total_Projects,
-- round(AVG(Ticket_Price_Cr), 2) as Avg_Price_Cr,
-- round(AVG(Amenity_Score), 2) as Avg_Amenity_Score
-- from housing_sales
-- group by Micro_Market
-- order by Total_Projects desc; 

-- 8. Top 5 builders by revenue and its success rate
-- select 
-- Developer_Name as Builder,
-- round(sum(Ticket_Price_Cr), 2) as Total_Revenue_Cr,
-- count(*) as Total_Properties,
-- sum(Booking_Flag) as Total_Booked,
-- round(sum(Booking_Flag) * 100.0 / COUNT(*), 2) as Success_Rate
-- from housing_sales
-- group by Developer_Name
-- order by Total_Revenue_Cr DESC
-- limit 5;  


-- 9. Configuration demand (MISSING)
-- select
-- Configuration, 
-- count(*) as Total_Bookings
-- from housing_sales
-- where Booking_Flag = 1
-- group by Configuration
-- order by Total_Bookings DESC;

-- 10. Quarterly builder contribution (MISSING)
-- select 
-- Developer_Name, 
-- Quarter_Label,
-- round(sum(Ticket_Price_Cr), 2) as Total_Sales_Cr
-- from housing_sales
-- group by Developer_Name, Quarter_Label
-- order by Quarter_Label, Total_Sales_Cr desc;

---

## Step 3 — Tableau: Interactive Dashboard

<!-- Tool: Tableau Public (Mac)   -->
<!-- Connection:Direct live connection to MySQL `luxury_housing` database -->

 <!-- 10 Visualizations Built -->

# Chart Title # Chart Type # Key Fields 

| 1 . Market Trends = Line Chart -- Quarter Label × Booking Count × Micro Market 
| 2 . Builder Performance = Bar Chart -- Developer Name × Total Revenue 
| 3 . Amenity Impact = Scatter Plot -- Amenity Score × Booking Conversion Rate 
| 4 . Booking Conversion = Stacked Bar -- Micro Market × Booking % 
| 5 . Configuration Demand = Pie Chart --  Configuration × Booking Count 
| 6 . Sales Channel Efficiency = Bar Chart -- Sales Channel × Conversion % 
| 7 . Quarterly Builder Contribution = Heatmap -- Developer × Quarter × Revenue 
| 8 . Possession Status Analysis = Clustered Bar -- Possession Status × Buyer Type 
| 9 . Geographical Insights = Bubble Chart -- Micro Market × Price × Booking Size 
| 10.Top Performers = Text/KPI Table -- Top 5 Builders × Revenue × Success Rate 

# Dashboard Features
- All 10 charts assembled into one interactive dashboard
- Colour-coded legends for Micro Market, Buyer Type, Configuration
- Title: Luxury Housing Sales Analysis — Bengaluru



# Business Insights & Analysis

 1. Market Leader
     Prestige is the #1 builder by total revenue at ₹1,16,749 Cr with a 50.77% booking success rate — the highest among all builders.

 2. Hottest Locality
     Bannerghatta Road  leads with 3,216 bookings — the most active micro-market in Bengaluru's luxury segment.

 3. Peak Season
     Q3-2024 (July–September) recorded the highest bookings at 6,375 — real estate firms should time launches and campaigns for this period.

4. Most Popular Configuration
     3BHK is the most in-demand with 16,825 bookings — closely followed by 5BHK+ (16,636) and 4BHK (16,552). Builders should prioritize 3BHK units.

5. Best Sales Channel
     Broker channel has the highest conversion rate at 50.19% — outperforming Online (49.82%), Direct (50.13%), and NRI Desk (49.92%). Investing in broker relationships gives the best ROI.

6. Buyer Behaviour by Possession Status
    - HNI buyers book Under Construction properties most (50.84%) — they invest early for lower prices
    - NRI buyers prefer Ready to Move properties (50.74%) — they cannot wait for construction

 7. Amenity Score Impact
     Properties with higher amenity scores (8–10) maintain consistent booking rates around 50% — amenities alone don't drive bookings but are a hygiene factor buyers expect.

8. Market Balance
     The overall booking split is nearly equal — 50,013 booked vs 49,987 not booked — indicating a healthy, balanced luxury real estate market in Bengaluru with no oversupply or undersupply.

 9. Pricing Consistency
     All builders price within a narrow band of ₹22,641–₹23,117 per sqft — indicating a mature, competitive luxury market where no single builder has significant pricing power.

10. Equal Market Distribution
     All 16 micro-markets have exactly 500 distinct projects — showing the dataset represents a well-distributed sample across all Bengaluru localities.

---

# Project Files

```
luxury housing/
--> elt.py                        = Data cleaning & feature engineering
--> data_load.py                  = Load cleaned data into MySQL
--> Luxury_Housing_Bangalore.csv  = Raw dataset (1,00,000 rows)
--> Luxury_Housing_Cleaned.csv    = Cleaned dataset (23 columns)
--> README.md                     = This documentation file
```

---

# How to Run This Project

```bash
# Step 1: Install dependencies
pip3 install pandas numpy sqlalchemy pymysql

# Step 2: Run data cleaning
python3 elt.py

# Step 3: Start MySQL and run data loading
python3 data_load.py

# Step 4: Open Tableau → Connect to MySQL → luxury_housing database
# Step 5: Open the saved Tableau workbook
```

---

# Technologies & Concepts Learned

| Technology # Concepts Applied 

1. Python / Pandas = read_csv, fillna, drop_duplicates, str methods, apply, lambda, dtype optimization 
2. NumPy = float32 for memory optimization 
3. SQLAlchemy = create_engine, to_sql, database connection 
4. MySQL = CREATE DATABASE, CREATE TABLE, INSERT, SELECT, GROUP BY, ORDER BY, AVG, SUM, COUNT, ROUND, WHERE, LIMIT 
5. Tableau Public = Dimensions vs Measures, Marks card, Filters, Dashboard assembly, Cross-chart filtering 

