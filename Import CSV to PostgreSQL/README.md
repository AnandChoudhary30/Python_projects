# Import CSV File into a Table in PostgreSQL Database
This code is a sample of how ETL workflow can be designed using Python. The code works in 3 stages as mentioned below:
<strong>
<ul>
    <li>Stage 1: Generate CSV file having some sample records using Random function will be generate.</li>
    <li>Stage 2: Data Transformation</li>
    <li>Stage 3: Upload Data into PostgreSQL table (append)</li>
</ul>
</strong>
Note: you can skip stage 1 if you have csv file ready with you. Just keep the csv in same folder where code file is kept.

### Stage 2: Data Transformation 
<ol type="a">
    <li> Remove records where there is no email id available</li>
    <li> Calculate total_amount = price * quantity</li>
    <li> Create columns year (int), month (int) and day_of_week (ex: Monday, Tuesday, etc)</li>
    <li> Create column "customer_segment"</li>
    <ul>
    <li>    0-49: Low</li>
    <li>    50-199: Medium</li>
    <li>    200<= High</li>
    </ul>
</ol>

### Stage 3: Upload Data 
I have tested 2 method to upload.
Method 1: row by row from dataframe which is surprisingly faster than method 2
Method 2: bulk upload from dataframe. Note: .tosql function used to upload data here for PostgreSQL is supported by "sqlalchemy" library

You can decide to choose either of the method to upload data into database. Both method are appending the data.

You can contact me for any query or looking forward to hire me for Full time or contract job.
### Contact: 
<ul>
  <li>Email: <a href="mailto:anand108ch@gmail.com">anand108ch@gmail.com</a></li>
  <li><a href="https://www.linkedin.com/in/anandchoudhary16/">LinkedIn</a></li>
  <li><a href="https://x.com/Anand_vrattamai">X/Twitter</a></li>
</ul>
