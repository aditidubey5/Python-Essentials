# cafe-sales

**Basic Details:**

- The file contains 10,000 entries
- There are 8 columns present in the file
- All columns have the data-type: object
- Memory used: 625.1+ KB
- There are no duplicate values

**Problems:**

- `Quantity`, `Price Per Unit` and `Total Spent` should be numeric
- `Transaction Date` should be a date
- Invalid entries such as `ERROR` and `UNKNOWN`
- Null values:
  Item: 333
  Quantity: 138
  Price Per Unit: 179
  Total Spent: 173
  Payment Method: 2579
  Location: 3265
  Transaction Date: 159

- Null values after replacing `ERROR` and `UNKNOWN` with nan:
  Item 625
  Quantity 308
  Price Per Unit 369
  Total Spent 337
  Payment Method 2885
  Location 3623
  Transaction Date 301

**What I did:**

- Replaced `ERROR` and `UNKNOWN` values with nan.
- Converted data type of `Transaction Date` to datetime
- Converted data type of `Quantity`, `Price Per Unit` and `Total Spent` to numeric
- Found the median price of each product and filled values accordingly
- Filled `Item`, `Payment Method`, and `Location` with `UNKNOWN`
- Removed 24 rows with null values that would cause hindrance in analysis
- Kept rows with missing dates, excluding them only from date-based analysis
