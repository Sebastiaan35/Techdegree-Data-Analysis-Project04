'''
This is Sebastiaan's entry for the fourth project of the Team Treehouse Data Analysis techdegree.
The goal is to have proof of understanding of SQL database operations with Python and SQLAlchemy
including:
- Reading CSV data into a database
- Exporting (backing up) data from a database into a CSV file
- Creating, Reading, Updating and Deleting entries in the database (CRUD)
- Analysing database data correctly
- Creating an application that allows on the one hand for the user to easily
execute said actions and, on the other hand, for those actions to be executed efficiently and
elegantly (Pythonically) using Python proper Python coding ;-)
'''

import csv
import datetime
import time
from sqlalchemy.orm import joinedload
from sqlalchemy import func
from models import Base, session, Brands, Product, engine


def menu():
    '''
    Displays the application's main menu and
    returns the user's selection.
    '''
    while True:
        print('''
          \n*** Inventory Management ***
          \rV) View Product
          \rN) New Product
          \rA) Analyse Inventory
          \rB) Backup
          \rX) Exit
          ''')
        choice = input('Choose an action please: ').strip().upper()
        if choice in ['V', 'N', 'A', 'B', 'X']:
            return choice
        input('Please choose one of the menu options.')


def sub_menu():
    '''
    Sub menu for edit and delete options
    '''
    while True:
        menu_choice = input('''
                            \nE) Edit product
                            \rD) Delete product
                            \rR) Return to main menu
                            \n Choose an action please: ''').strip().upper()
        if menu_choice not in ['E', 'D', 'R']:
            input('Please choose a valid action')
        else:
            return menu_choice


def edit_menu():
    '''
    Edit menu for editing specific product attributes
    '''
    while True:
        menu_choice = input('''
                            \nA) Edit name
                            \rB) Edit price
                            \rC) Edit quantity
                            \rD) Edit date updated
                            \rE) Brand ID
                            \n Choose a product attribute to update please: ''').strip().upper()
        if menu_choice not in ['A', 'B', 'C', 'D', 'E']:
            input('Please choose a valid action')
        else:
            return menu_choice


def clean_date(date):
    '''
    Cleans the date string
    '''
    split = date.split('/')
    try:
        month = int(split[0])
        day = int(split[1])
        year = int(split[2])
        return datetime.date(year, month, day)
    except ValueError:
        input('''\n******** Date Error ********
              \rThe date format should include a valid Month, Day and Year.
              \rE.g.: 12/28/2018.
              \rPress enter to try again.
              \r*******************************''')
        return None


def get_date():
    '''
    Get date from user
    '''
    while True:
        date = input('Please provide a date in the following format: 12/28/2018: ').strip()
        date_li = date.split('/')
        try:
            month = int(date_li[0])
            day = int(date_li[1])
            year = int(date_li[2])
            return datetime.date(year, month, day)
        except (ValueError, IndexError):
            print('Please enter a valid date, e.g. 12/28/2018. Try again.')


def clean_price(price):
    '''
    Cleans the csv price data - String to Integer
    '''
    try:
        return int(round(float(price[1:])*100, 0))
    except ValueError:
        input('''\n ******** Price Error ********
            \rThis function expects a number directly preceded by a currency symbol.
            \rExample: 24.67
            \rPress enter to try again.
            \r***********************************
            ''')
        return None


def get_price():
    '''
    Get price data from user in cents
    '''
    while True:
        price = input('Please provide the product price: ').strip()
        try:
            return int(round(float(price)*100,2))  # Returns price in cents
        except ValueError:
            print("Price should be a number, e.g. 24.67. Try again.")


def get_product_id(id_options):
    '''
    Shows product options (ID and name) and retrieves a product id from the user
    '''
    while True:
        id_str = input(f'''\nOptions:
                \rWhat product would you like to view?
                \rPlease choose the id of one of the following: {id_options} ''')
        error_message = f"""
            ****** ID ERROR ******
            The id can only be one of the following: '{id_options.keys()}'.
            You entered '{id_str}' which is not a valid option
            Press Enter to try again.
            *************************
            """
        try:
            product_id = int(id_str)
        except ValueError:
            input(error_message)
        else:
            if product_id in id_options:
                return product_id
            input(error_message)


def get_brand_id():
    '''
    Shows brand options (ID and name) and retrieves a brand id from the user
    '''
    id_options = {}
    for brand in session.query(Brands):
        id_options[brand.brand_id] = brand.brand_name
    while True:
        print(f'''The following brand id's are available {id_options}''')
        brand_id_choice = input('Which brand id do you want to add? ')
        try:
            if int(brand_id_choice) in id_options:
                return int(brand_id_choice)
        except ValueError:
            print('Your entry was not a valid id. Please try again.')


def edit_product(current_product):
    '''
    Asks the user what product feature should be changed,
    asks for information, and makes the required changes
    '''
    while True:
        # Display the change options including the option to return to the main menu
        choice = edit_menu()
        columns = ['product_name', 'product_price', 'product_quantity', 'date_updated', 'brand_id']
        col_to_edit = columns[ord(choice.upper()) - ord('A')]
        cur_val_announce = 'The current value of this feature is: '
        curval = getattr(current_product, col_to_edit)
        if col_to_edit == 'product_price':
            print(f'{cur_val_announce}${round(curval/100,2):.2f}')
            new_value = get_price()
        elif col_to_edit == 'date_updated':
            print(f'{cur_val_announce}{curval.month}/{curval.day}/{curval.year}')
            new_value = get_date()
        elif col_to_edit == 'brand_id':
            print(f'{cur_val_announce}{curval}')
            new_value = get_brand_id()
        else:
            print(f'{cur_val_announce}{curval}')
            new_value = input('What would you like to change the value to? ')
        # Only update the database if the new value is different. Otherwise inform user.
        if curval != new_value:
            setattr(current_product, col_to_edit, new_value)
            session.commit()
            if col_to_edit == 'product_price':
                print(f"{col_to_edit} updated to ${new_value/100:.2f}")
            elif col_to_edit == 'date_updated':
                dat = f'{new_value.month}/{new_value.day}/{new_value.year}'
                print(f"{col_to_edit} updated to {dat}")
            else:
                print(f"{col_to_edit} updated to {new_value}")
        else:
            print('You entered the same value as the one that currently exists.'
                  '\nNo changes were made.')
        # End function unless 'A' or 'a' is entered
        if input('''Would you like to make any further changes?
                \rA) Yes
                \rB) No\n''').strip().upper() != 'A':
            return


def new_product():
    '''
    Asks for all information for a new product and stores this in the database if
    either it doesn't exist yet or the date updated is newer than the existing product
    '''
    new_pro_di = {}
    while True:
        product_name = input("What is the name of the product? ").strip()
        if product_name:
            new_pro_di['product_name'] = product_name
            break
        print("Empty entries or space-only entries are not permitted.")
    while True:
        product_quantity = input('What number of products should be registered?')
        try:
            new_pro_di['product_quantity'] = int(product_quantity)
            break
        except (ValueError, TypeError):
            print("Please input a whole number.")
    new_pro_di['product_price'] = get_price()
    new_pro_di['date_updated'] = get_date()
    new_pro_di['brand_id'] = get_brand_id()
    new_pro = Product(**new_pro_di)
    # Only commit new product to the database if the product is not yet in the database or
    #  the date_updated is newer
    oldpro = session.query(Product).filter(Product.product_name == product_name).first()
    if oldpro is None or oldpro.date_updated < new_pro.date_updated:
        if oldpro is not None:
            session.delete(oldpro)
            print('An old product with the same name was replaced since this\
                   product has a newer updated date')
        else:
            print('Product added!')
        # In case the last product is removed the new product gets the same id
        session.add(new_pro)
        session.commit()
        print(f'''\nThe product you added contains the following info:
        \r Product Name: {new_pro.product_name}
        \r Product Price: ${new_pro.product_price/100:.2f}
        \r Product Quantity: {new_pro.product_quantity}
        \r Date Updated: {new_pro.date_updated.month}/{new_pro.date_updated.day}/{new_pro.date_updated.year}
        \r Brand ID and Name: {new_pro.brand_id} - {new_pro.brand.brand_name}
        ''')
        time.sleep(2)
    elif oldpro is not None and oldpro.date_updated >= new_pro.date_updated:
        print("The new product wasn't added since the old products updated date was the same or\
               newer")


def add_csv():
    '''
    Add brands and inventory from csv files to database tables
    if they aren't in the DB already
    '''
    # Add the brands to the database if they don't exist yet
    with open('brands.csv', encoding='utf-8') as csvfile:
        data = csv.reader(csvfile)
        next(data, None)
        for row in data:
            brand_in_db = session.query(Brands).filter(Brands.brand_name == row[0]).one_or_none()
            if brand_in_db is None:
                new_brand = Brands(brand_name=row[0])
                session.add(new_brand)
    # Add inventory to database if the name of the product doesn't exist yet or
    # the updated date is newer
    with open('inventory.csv', encoding='utf-8') as csvfile:
        data = csv.reader(csvfile)
        next(data, None)
        for row in data:
            product_price_clean = clean_price(row[1])
            date_updated_clean = clean_date(row[3])
            product_in_db = session.query(Product).filter(Product.product_name == row[0]).first()
            brand = session.query(Brands).filter(Brands.brand_name == row[4]).first()
            product_to_add = Product(product_name=row[0],
                                     product_price=product_price_clean,
                                     product_quantity=row[2],
                                     date_updated=date_updated_clean,
                                     brand_id=brand.brand_id if brand else None)
            if product_in_db is None:
                session.add(product_to_add)
            elif product_in_db.date_updated < date_updated_clean:
                session.delete(product_in_db)
                session.add(product_to_add)
    session.commit()


def backup_to_csv():
    '''
    Backup the entire database to a csv called backup.csv
    '''
    filename = "backup.csv"
    header = ['product_name', 'product_price', 'product_quantity', 'date_updated', 'brand_name']
    rows = []

    # Fetch products and their brands in one query
    products = session.query(Product).options(joinedload(Product.brand)).all()

    for pro in products:
        product_name = pro.product_name
        product_price = f"${pro.product_price / 100:.2f}"
        product_quantity = pro.product_quantity
        date_updated = f"{pro.date_updated.month}/{pro.date_updated.day}/{pro.date_updated.year}"
        brand_name = pro.brand.brand_name if pro.brand else ""
        rows.append([product_name, product_price, product_quantity, date_updated, brand_name])

    with open(filename, mode="w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(header)
        writer.writerows(rows)
        print(f'{filename} created successfully!')
        time.sleep(1)


def analysis():
    '''
    Provide an analysis on the inventory
    '''
    most_expensive_product = (
                session.query(Product)
                .order_by(Product.product_price.desc())
                .first()
                )
    least_expensive_product = (
        session.query(Product)
        .order_by(Product.product_price)
        .first()
    )
    product_count_label = func.count(Product.product_id).label("product_count")
    total_quantity_label = func.sum(Product.product_quantity).label("total_quantity")

    brand_summary = (
        session.query(
            Brands.brand_name,
            product_count_label,
            total_quantity_label
        )
        .outerjoin(Product)
        .group_by(Brands.brand_id, Brands.brand_name)
        .order_by(total_quantity_label.desc())
        .first()
    )

    if brand_summary:
        brand_name, brand_product_count, brand_total_quantity = brand_summary
    else:
        brand_name, brand_product_count, brand_total_quantity = None, 0, 0

    # Newest product
    newest_product_obj = session.query(Product).order_by(Product.date_updated.desc()).first()

    print(
        f"\nThe most expensive product: "
        f"{most_expensive_product.product_name if most_expensive_product else 'N/A'}"
        f"\nThe least expensive product: "
        f"{least_expensive_product.product_name if least_expensive_product else 'N/A'}"
        f"\nThe brand with the most products: {brand_name or 'N/A'} "
        f"({brand_product_count} products and a total quantity of {brand_total_quantity})"
        f"\nThe newest product: {newest_product_obj.product_name if newest_product_obj else 'N/A'}"
    )


def view_product(product_id, the_product):
    '''
    View product details
    '''
    print(f'\nThe product id {product_id} corresponds to: {the_product.product_name}'
          f' - brand name {the_product.brand.brand_name}.'
          f'\nThere are currently {the_product.product_quantity} of these in stock.'
          f'\nThe price is ${the_product.product_price/100:.2f} and '
          f'the last inventory update was on '
          f"{the_product.date_updated.month}/{the_product.date_updated.day}/"
          f"{the_product.date_updated.year}."
            )


def app():
    '''
    Main application
    '''
    while True:
        choice = menu()
        # prepare all product ids
        id_options = {}
        for product in session.query(Product):
            id_options[product.product_id] = product.product_name
        # View a product in the database
        if choice == 'V':
            product_id = get_product_id(id_options)
            the_product = session.query(Product).filter(Product.product_id == product_id).first()
            view_product(product_id, the_product)
            choice = sub_menu()
            # Edit a product suing the submenu
            if choice == 'E':
                edit_product(the_product)
            # Delete a product suing the submenu
            elif choice == 'D':
                if input('Are you sure you want to delete this entry? y/N').strip().upper() == 'Y':
                    session.delete(the_product)
                    session.commit()
                    print('The product has now been deleted.')
                    time.sleep(1)
            # Return to the main menu
            elif choice == 'R':
                continue
        # Add a new product to the database
        elif choice == 'N':
            new_product()
            time.sleep(1)
        # Analysis of products and brands
        elif choice == 'A':
            analysis()
            time.sleep(2)
        elif choice == 'B':
            backup_to_csv()
        elif choice == 'X':
            print("Thanks for using Sebastiaan's product app")
            break


if __name__ == '__main__':
    Base.metadata.create_all(engine)
    add_csv()
    app()
