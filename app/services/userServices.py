from app.models.db import get_db_connection
import traceback

def create_user(data):
    try:
        connection = get_db_connection()
        cursor = connection.cursor()

        insert_query = """
            INSERT INTO user (
                first_name, last_name, contact, email, upwork_profile,
                title, hourly_rate, milestone_rate, connects_balance,
                password
            ) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s,%s)
        """

        cursor.execute(insert_query, (
            data['first_name'], data['last_name'], data['contact'], data['email'],
            data['upwork_profile'], data['title'], data['hourly_rate'],
            data['milestone_rate'], data['connects_balance'],data['password']
        ))
        connection.commit()
        
    except Exception as e:
        print("Error inserting user into DB:", e)
        return "Internal Server Error: Could not load users", 500
         
    finally:
        cursor.close()
        connection.close()

def edit_user(data):
    try:
        connection = get_db_connection()
        cursor = connection.cursor()

        update_query = """
                UPDATE user 
                SET first_name = %s,
                last_name = %s,
                contact = %s,
                upwork_profile = %s,
                title = %s,
                hourly_rate = %s,
                milestone_rate = %s,
                connects_balance = %s
                WHERE email = %s
            """
        
        cursor.execute(update_query, (
            data['first_name'], 
            data['last_name'], 
            data['contact'], 
            data['upwork_profile'], 
            data['title'], 
            data['hourly_rate'], 
            data['milestone_rate'], 
            data['connects_balance'], 
            data['email']
        ))
        connection.commit()
    except Exception as e:
        print("Error updating user into DB:", e)
    finally:
        cursor.close()
        connection.close()

def get_users():
    try:
        connection = get_db_connection()
        cursor = connection.cursor()

        get_query = "Select * FROM User WHERE email IN (SELECT user_email from relationships Where status = 'Active')"

        cursor.execute(get_query)
        rows = cursor.fetchall()

        column_names = []
        for column in cursor.description:
            column_names.append(column[0])
        
        users = []

        for row in rows:
            user_dict = {}
            for index in range(len(column_names)):
                column_name = column_names[index]
                values = row[index]
                user_dict[column_name] = values
            users.append(user_dict)

        return users
    except Exception as e:
        print("Error fetching data from DB: ",e)
    finally:
        cursor.close()
        connection.close()

def get_user_by_email(email):
    try:
        connection = get_db_connection()
        cursor = connection.cursor()

        query = "SELECT * FROM user WHERE email = %s"
        cursor.execute(query, (email,))

        row = cursor.fetchone()

        column_names = []
        for column in cursor.description:
            column_names.append(column[0])

        user = {}
        for index in range(len(column_names)):
            column_name = column_names[index]
            values = row[index]
            user[column_name] = values

        return user
    except Exception as e:
        print("Error fetching data from DB: ",e)
    finally:
        cursor.close()
        connection.close()


def get_user_by_role():
    try:
        connection = get_db_connection()
        cursor = connection.cursor()

        query = "SELECT * FROM user WHERE email In (Select user_email FROM relationships WHERE role = %s)"
        cursor.execute(query,('Team Member',))

        rows = cursor.fetchall()

        column_names = []
        for column in cursor.description:
            column_names.append(column[0])

        users = []

        for row in rows:
            user_dict = {}
            for index in range(len(column_names)):
                column_name = column_names[index]
                values = row[index]
                user_dict[column_name] = values
            users.append(user_dict)
        
        print(users,"dbrole")
        return users
    except Exception as e:
        print("Error fetching data from DB: ",e)
    finally:
        cursor.close()
        connection.close()


def edit_password(email,password):
    try:
        connection = get_db_connection()
        cursor = connection.cursor()

        update_query = """
                UPDATE user 
                SET 
                password = %s
                WHERE email = %s
            """
        
        cursor.execute(update_query, (
           password,
           email
        ))
        connection.commit()
    except Exception as e:
        print("Error updating user into DB:", e)
    finally:
        cursor.close()
        connection.close()