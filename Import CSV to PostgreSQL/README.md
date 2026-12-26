# Import CSV File into a Table in PostgreSQL Database

### Stage 1: Generate CSV file having some sample records using Random fumction will be generate.

### Stage 2: Data Transformation

### Stage 3: Upload Data into PostgreSQL table (append)

Note: you can skip stage 1 if you have csv file ready with you. Just keep the csv in same folder where code file is kept.

### Stage 2: Data Transformation 
a) remove records where there is no email id available
b) calculate total_amount = price * quantity
c) create columns year (int), month (int) and day_of_week (ex: Monday, Tuesday, etc)
c) create column "customer_segment"
    0-49: Low
    50-199: Medium
    200<= High
### Stage 3: Upload Data 
I have tested 2 method to upload.
Method 1: row by row from dataframe which is surprisingly faster than method 2
Method 2: bulk upload from dataframe. Note: .tosql function used to upload data here for PostgreSQL is supported by "sqlalchemy" library

You can decide to choose either of method to upload data into database. Both method are appending the data.

You can contact me for any query or looking forward to hire me for Full time or contract job.
### Contact: 
<ul>
  <li>Email: <a href="mailto:anand108ch@gmail.com">anand108ch@gmail.com</a></li>
  <li><a href="https://www.linkedin.com/in/anandchoudhary16/">LinkedIn</a></li>
  <li><a href="https://x.com/Anand_vrattamai">X/Twitter</a></li>
</ul>
