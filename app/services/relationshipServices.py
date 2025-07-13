from app.models.db import get_db_connection
import traceback

def create_relationship(data):
    try:
        connection = get_db_connection()
        cursor = connection.cursor()

        print(data)

        insert_query = """
            INSERT INTO relationships (
                user_email, manager_email, role, status
            ) VALUES (%s, %s, %s, %s)
        """

        cursor.execute(insert_query, (
            data['user_email'], data['manager_email'], data['role'], data['status'],
        ))
        connection.commit()
        
    except Exception as e:
         print("Error inserting user into DB:", e)
         
    finally:
        cursor.close()
        connection.close()

def edit_relationship(data):
    try:
        connection = get_db_connection()
        cursor = connection.cursor()
        print(data)
        update_query = """
                UPDATE relationships
                SET user_email = %s,
                manager_email = %s,
                role = %s,
                status = %s
                WHERE user_email = %s
            """
        print("With data:", (
            data['manager_email'],
            data['role'],
            data['status'],
            data['user_email']
        ))
        
        cursor.execute(update_query, (
            data['user_email'], 
            data['manager_email'], 
            data['role'], 
            data['status'], 
            data['user_email'], 
        ))
        connection.commit()
    except Exception as e:
        print("Error updating user into DB:", e)
    finally:
        cursor.close()
        connection.close()

def get_user_relationship(user_email):
    try:
        connection = get_db_connection()
        cursor = connection.cursor()

        get_query = "Select * FROM relationships WHERE user_email = %s"

        cursor.execute(get_query,(
            user_email, 

        ))
        row = cursor.fetchone()

        column_names = []
        for column in cursor.description:
            column_names.append(column[0])

        user_relationship = {}
        for index in range(len(column_names)):
            column_name = column_names[index]
            values = row[index]
            user_relationship[column_name] = values

        print(user_relationship)
        return user_relationship
    except Exception as e:
        print("Error fetching data from DB: ",e)
    finally:
        cursor.close()
        connection.close()
