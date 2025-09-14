# Grocery Store Inventory

# Techdegree-Data Analysis-Project04
Teamtreehouse - Data Analysis Techdegree - Project 4

This is Sebastiaan's entry for the fourth project of the Team Treehouse Data Analysis techdegree. The goal is to have proof of understanding of SQL database operations with Python and SQLAlchemy including:
- Reading CSV data into a database
- Exporting (backing up) data from a database into a CSV file
- Creating, Reading, Updating and Deleting entries in the database (CRUD)
- Analysing database data correctly
- Creating an application that allows on the one hand for the user to easily execute said actions and, on the other hand, for those actions to be executed efficiently and elegantly (Pythonically) using Python proper Python coding ;-)


Credits
ChatGPT was consulted for guidance on improving code efficiency and clarity, 
specifically regarding the use of:
- SQLAlchemy's joinedload for optimised queries
- Python string formatting with .2f
- setattr and getattr for dynamic attribute handling
- SQLAlchemy's func for database analysis operations


Assumptions
- No unexpected database errors will occur: The following logic has been omited:
    try:
        session.commit()
    except Exception as e:
        session.rollback()
        print(f"Error committing to database: {e}")
- The database will never be empty. An analysis on an empty database will currently result in an error.
- No zero quantities will be entered for products


https://teamtreehouse.com/projects/grocery-store-inventory#instructions
The instructions given are as follows:


Project Instructions
To complete this project, follow the instructions below. If you get stuck, ask a question on Slack or in the Treehouse Community.

 19 steps
Create a new virtual Python environment
Create a virtual environment in your project's directory by running the following command in your terminal:

python -m venv env
NOTE: The environment (./env) folder and files pertaining to your virtual environment should not be added to your GitHub repo.

Activate your new virtual Python environment
Activate the virtual environment by running the following command in your terminal for students using macs:

If using Mac/Linux:

source ./env/bin/activate
If using Windows:

.\env\Scripts\activate
Install required dependencies into your Python environment
Install the project requirements by running the following command in your terminal:

pip install sqlalchemy
Make sure you freeze the dependencies into a requirements.txt file by then running this command in your terminal:

pip freeze > requirements.txt
Create a .gitignore file
Create a new file in your project directory called .gitignore. Add your virtual environment folder (usually "env") to the .gitignore file. Add __pycache__ to the .gitignore file.

Create your application file
Create a new file in your project directory called app.py. Be sure to import the appropriate Python and SQLAlchemy modules at the top of this file.

Initialize your Sqlite database
Initialize a Sqlite database called inventory.db.

Create your database model called Brands
Create a model called Brands that the SQLAlchemy ORM will use to build the database. The Brands model should have two attributes: brand_id and brand_name. Use SQLALchemy’s built-in primary_key functionality for the brand_id field, so that each product will have an automatically generated unique identifier.

Create your database model called Product
Create a model called Product that the SQLAlchemy ORM will use to build the database. The Product model should have six attributes: product_id, product_name, product_quantity, product_price, date_updated, and brand_id which will be a foreign key. Use SQLALchemy’s built-in primary_key functionality for the product_id field, so that each product will have an automatically generated unique identifier.

Connect the database and create tables
In your dunder main method:

Ensure you are connected to the database you created/initialized
Ensure you load the CSV products data into the created table
Run the application so the user can make menu choices and interact with the application.
Read in the Brands CSV data
Read the brands.csv, and add them into the Brands table in the database:

the value for brand_id will be stored as SQLAlchemy’s built-in primary_key
the value for brand_name will be stored as a string
Read in the Inventory CSV data
Read the inventory.csv. Be sure to clean up the data before adding each product into the Products table in the database:

the value for product_id will be stored as SQLAlchemy’s built-in primary_key
the value for product_name will be stored as a string
the value for product_quantity will be stored as an integer
the value for product_price will be stored as an integer and converted to cents ($3.19 becomes 319, for example)
the value for date_updated will be stored as a Date object.
the value for brand_id will be an integer and a foreign key that is the brand’s id number from the brands table
Hint: You'll need to run a query to find the brand’s id.
Create a Menu to make selections
Create a function to handle interaction with the user of your app. This function should prompt the user to enter V in order to view the details of a single product in the database, N to add a new product to the database, A to view an analysis, or B to make a backup of the entire contents of the database.

Menu validation
When entering input for the menu selection feature, add extra validation that ensures if the User enters any other character besides V, N, A, or B it will notify them of their error and prompts them again for their menu input.

Displaying a product by its ID - Menu Option V
Create a function to handle getting and displaying a product by its product_id. When selecting option V, If the user enters a product ID that does not exist, a human-readable error message will be displayed, and the user will be prompted to try again.

Adding a new product to the database - Menu Option N
Create a function to handle adding a new product to the database. This function should prompt the user to enter the product's name, quantity, price, and brand name. The function must process the user-provided value for price from a string to an int. Be sure the value you stored for the price field to the database is converted to cents ($2.99 becomes 299, for example).

Analyzing the Database - Menu Option A
Create a function to display an analysis of the products in the database.

What is the most expensive item in the database?
What is the least expensive item?
Which brand has the most products in the database?
Backup the database (Export new CSV) - Menu Option B
Create a function to handle making backups of the database. The backups should be written to a .csv file.

Include only production-ready files
Since inventory.db and backup.csv will be generated by the end-user as they interact with the app, both files should be removed before submitting your project. Ensure that the app still runs without these files.

Before submitting the project
Before you submit your project, check off each item in the project submissions checklist below.

 I have read all of the project instructions, including the “How you’ll be graded” section for this project.

 I understand what is needed to receive a Meets or Exceeds Expectations grade, and asked for clarification about grading requirements on Slack if necessary.

 My GitHub repo for this project contains only this project, only files needed to make this project run, and a README.md file providing details about my project.

 I wrote all of my own code for this project. Any code included in my project that I did not write myself is appropriately attributed to its source.

 I have completed all of the project requirements and believe the project is ready to receive a meets or exceeds expectation grade.

 I have received a preliminary review of my project in Slack to catch anything I might have missed.

 I understand that in order to receive an Exceeds Expectations grade, I must complete all extra credit items.

 I understand that what I submit is what will get reviewed and that when I submit my project, any changes I make after the submission won't be seen by my reviewer.

Extra Credit
To get an "exceeds" rating, complete all of the steps below:

 5 steps
Avoiding duplicate products
When importing product data into the database from inventory.csv file, add an additional check before that product is added so that if a duplicate product name is found, the app will save the data that was most recently updated for that existing record. A good way to build and test this is to duplicate the last item in inventory.csv and changing the date.

Menu option: V
When viewing a product, the user should have the ability to edit or delete the product.
When viewing the product, the brand name should be displayed instead of the brand id
Menu option: N
When selecting option N, if a duplicate product name is found while the product is attempting to be added to the database, the app will check to see which product entry was most recently updated and only save that data.

Menu option: A
When selecting option A, you’ve provided more analysis data beyond the three in the instructions.

Menu option: B
When selecting option B, the backup CSV output file should contain a single header row with all the appropriate field titles. This backup.csv should be formatted exactly the same way as inventory.csv, so much so that it can replace inventory.csv and the app will still import data correctly.

NOTE: Getting an "Exceed Expectations" grade.

See the rubric in the "How You'll Be Graded" tab above for details on what you need to receive an "Exceed Expectations" grade.
Passing grades are final. If you try for the "Exceeds Expectations" grade, but miss an item and receive a “Meets Expectations” grade, you won’t get a second chance. Exceptions can be made for items that have been misgraded in review.
Always mention in the comments of your submission or any resubmission, what grade you are going for. Some students want their project to be rejected if they do not meet all Exceeds Expectations Requirements, others will try for all the "exceeds" requirement but do not mind if they pass with a Meets Expectations grade. Leaving a comment in your submission will help the reviewer understand which grade you are specifically going for


https://teamtreehouse.com/projects/grocery-store-inventory#how-you-ll-be-graded
How You'll Be Graded

To get a passing grade you'll need to submit a project that meets the following requirements. If your project receives a "Needs Work" rating on any of these tasks, then you'll need to edit your project and re-submit it until it "Meets" or "Exceeds" each task requirement.

 Needs Work
 Meets Expectations
 Exceeds Expectations
Keep your repo tidy	
Your repository includes either the virtual environment folder used during development or __pycache__.

The repository does not contain the virtual environment folder nor the __pycache__.

N/A

Database setup	
One or more of the following items were missed:

The Sqlite database was not named inventory.db.

The products table was not created in the database using the Product model defined

The brands table was not created in the database using the Brands model defined

A Sqlite database named inventory.db was created

The products table was created in the database using the Product model defined

The brands table was created in the database using the Brands model defined

N/A

The Brands model	
One or more of your fields did not match your Product model.

brand_id (Must be uniquely auto-generated)

brand_name

The Brand model should have 2 columns:

brand_id (Must be uniquely auto-generated)

brand_name
NOTE: The value for each brand_id should be a unique value that is auto-generated by SQLAlchemy.

N/A

The Product model	
One or more of your fields did not match your Product model.

product_id (Must be uniquely auto-generated)

product_name

product_quantity

product_price

date_updated

brand_id

Must be a foreign key
The Product model should have 6 columns:

product_id
product_name
product_quantity
product_price
date_updated
brand_id (foreign key)
NOTE: The value for each product_id should be a unique value that is auto-generated by SQLAlchemy.

N/A

CSV to Database	
One or more of the items below were not cleaned or inserted as the proper type.

product_quantity must be an Integer.
product_price must be an Integer.
date_updated must be a Date object.
brand_id must be an integer and foreign key on the products table
All data from inventory.csv and brands.csv were read and cleaned before adding it to the database.

product_quantity was stored as an Integer.
product_price was stored as an Integer converted to cents (Ex. $3.19 becomes 319)
date_updated will be stored as a Date object.
brand_id must be an integer and foreign key on the products table
N/A

Add existing data to the database	
The data from the inventory.csv and brands.csv files did not add all products/brands and/or added products/brands with incorrect values.

product_quantity as an Integer
product_price as an Integer
date_updated as a Date object
brand_id must be an integer and foreign key on the products table
The app successfully adds each product contained in the inventory.csv file to the database, with the correct value in the correct column.

product_quantity as an Integer
product_price as an Integer
date_updated as a Date object
brand_id must be an integer and foreign key on the products table
The brands.csv file has also been added to the database.

When the contents of inventory.csv are being imported and a duplicate product name is found, the app will check to see which product entry was most recently updated and overwrite existing data.

Menu prompts	
The menu did not contain one or more of the following menu options :

"View a single product's inventory"
"Add a new product to the database"
“View an analysis”
"Make a backup of the entire inventory"
Allowing input from the user as: V, N, A, or B, respectively.

If the user enters any character other than V, N, A, or B, the app crashes.

When the program is run:

The user should be prompted with a simple menu of the following options:

"View a single product's inventory"
"Add a new product to the database"
“View an analysis”
"Make a backup of the entire inventory"
NOTE: The user will be able to make this selection by pressing a single character (V, N, A, or B, respectively)

If the user enters any character other than V, N, A, or B, then the app will notify them of their error and they can try again.

N/A

Menu option: V	
Entering V at the menu prompt did not perform the correct actions to display the proper data and/or the database was not queried.

If the user enters a product ID that does not exist, no human-readable error message was displayed, and the user was not prompted to try again.

When the user enters V, the User is prompted to enter a product ID number, and after doing so, a human-readable print of the correct product's information will be displayed in the terminal.

NOTE: Product information data should always be queried from the database.

If the user enters a product ID that does not exist, a human-readable error message will be displayed, and the user will be prompted to try again.

After choosing a product, the user has the ability to edit or delete the product which is then reflected in the database.

When viewing a product, the brand name is shown instead of the brand id.

Menu option: N	
Entering N at the menu prompt did not perform one or more of the correct actions:

input the Product Name
input the Product Quantity
input the Product Price
input the Brand Name
successfully save to the database
When the user enters N, they are prompted to enter a product's name, then the product's quantity, then the product's price, and the brand name. This product will then be successfully entered into the database.

When entering this product into the database, if a duplicate product name is found, the app will update the conflicting entry with the information just provided.

Menu option: A	
Entering A at the menu prompt did not perform one or more of the correct actions:

the most expensive item in the database
the least expensive item
the brand that has the most products in the database
When the user enters A,

the most expensive item in the database
the least expensive item
the brand that has the most products in the database
You also created 2+ more analysis points for the user to view.

Menu option: B	
Entering B at the menu prompt did not perform one or more of the correct actions:

A CSV file named backup_inventory.csv and backup_brands.csv were generated and stored in the project folder.
The CSV contents were not correct.
When the user enters B:

Create csv files called backup_inventory.csv and backup_brands.csv. It should contain the current contents of the database tables.

NOTE: Each product must be on its own line, with each field value separated by a comma. This file must be generated into the project folder.

The CSV files contain a header row with the field titles.

The data is in the same format as the original CSV with the price as $0.00 rather than cents, date as m/d/yyyy, and the brand id as the brand name

