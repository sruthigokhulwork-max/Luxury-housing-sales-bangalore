USE luxury_housing;
-- CREATE TABLE housing_sales(
--     Property_ID VARCHAR(20),
--     Micro_Market VARCHAR(100),
--     Project_Name VARCHAR(100),
--     Developer_Name VARCHAR(100),
--     Unit_Size_Sqft FLOAT,
--     Configuration VARCHAR(20),
--     Ticket_Price_Cr FLOAT,
--     Transaction_Type VARCHAR(50),
--     Buyer_Type VARCHAR(50),
--     Purchase_Quarter DATE,
--     Connectivity_Score FLOAT,
--     Amenity_Score FLOAT,
--     Possession_Status VARCHAR(50),
--     Sales_Channel VARCHAR(50),
--     NRI_Buyer VARCHAR(10),
--     Locality_Infra_Score FLOAT,
--     Avg_Traffic_Time_Min FLOAT,
--     Buyer_Comments TEXT,
--     Price_per_Sqft FLOAT,
--     Booking_Flag INT,
--     Quarter_Number INT,
--     Year INT,
--     Quarter_Label VARCHAR(20)
-- );

-- SHOW TABLES;
-- SELECT * FROM housing;
-- DROP TABLE IF EXISTS housing;

-- TRUNCATE TABLE housing_sales;


-- select * from housing_sales

-- 1. To check whether the loaded rows in py matches the number of rows in mysql
 --  select count(*) as Total_Records
--   from housing_sales
 
-- 2.To know how many properties are booked or not
  -- select Booking_Flag,
--   count(*) as count
--   from housing_sales
--   group by Booking_Flag;

-- 3.To check the average ticket price per developer(to know who charges the most)
-- select Developer_Name,
-- round(AVG(Price_per_Sqft), 2) as Avg_Price_Cr,
-- count(*) AS Total_Properties
-- from housing_sales
-- group BY Developer_Name
-- order BY Avg_Price_Cr DESC; 

-- 4. To know the areas having more bookings using micro markets
-- select Micro_Market,
-- count(*) as total_bookings
-- from housing_sales
-- where Booking_Flag = 1
-- group by Micro_Market
-- order by total_bookings desc
-- limit 10;

-- 5. To know the areas having less bookings using micro markets
-- select Micro_Market,
-- count(*) as total_bookings
-- from housing_sales
-- where Booking_Flag = 1
-- group by Micro_Market
-- order by total_bookings asc
-- limit 10;
 
-- 6. To find the aveerage amenity score to booking rate-> to check whether the better score lead to more bookings
--  select 
-- round(Amenity_Score,0) as rounded_score,
-- count(*) as total_properties,
-- sum(Booking_Flag) as total_bookings,
-- round(sum(Booking_Flag)*100.0/count(*),2) as booking_rate
-- from housing_sales
-- group by round(Amenity_Score,0)
-- order by rounded_score;

-- SELECT MIN(Amenity_Score), MAX(Amenity_Score) 
-- FROM housing_sales;

-- 7.to know which sales channel converts best
-- select Sales_Channel,
-- count(*) as Total,
-- sum(Booking_Flag) AS Booked,
-- round(sum(Booking_Flag) * 100.0 / count(*), 2) as conversion_rate
-- from housing_sales
-- group by Sales_Channel
-- ORDER BY conversion_rate DESC;

-- 8.How do bookings trend across quarters?
-- select Quarter_Label,
-- count(*) as Total_Properties,
-- sum(Booking_Flag) as Total_Booked,
-- round(AVG(Ticket_Price_Cr), 2) as Avg_Price_Cr
-- from housing_sales
-- group by Quarter_Label, Quarter_Number, year
-- order by year, Quarter_Number;

-- 9. Possession status vs buyer type
select  
Possession_Status,
Buyer_Type,
count(*) as Total_Properties,
sum(Booking_Flag) as Total_Booked,
round(sum(Booking_Flag) * 100.0 / COUNT(*), 2) as Booking_rate
from housing_sales
group by Possession_Status, Buyer_Type
order by Possession_Status, Booking_rate DESC; 

-- 10.Geographical concentration
-- select 
-- Micro_Market,
-- count(distinct Project_Name) as Total_Projects,
-- round(AVG(Ticket_Price_Cr), 2) as Avg_Price_Cr,
-- round(AVG(Amenity_Score), 2) as Avg_Amenity_Score
-- from housing_sales
-- group by Micro_Market
-- order by Total_Projects desc; 

-- 11. Top 5 builders by revenue and its success rate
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

-- 12. Configuration demand (MISSING)
-- select
-- Configuration, 
-- count(*) as Total_Bookings
-- from housing_sales
-- where Booking_Flag = 1
-- group by Configuration
-- order by Total_Bookings DESC;

-- 13. Quarterly builder contribution (MISSING)
-- select 
-- Developer_Name, 
-- Quarter_Label,
-- round(sum(Ticket_Price_Cr), 2) as Total_Sales_Cr
-- from housing_sales
-- group by Developer_Name, Quarter_Label
-- order by Quarter_Label, Total_Sales_Cr desc;
 














