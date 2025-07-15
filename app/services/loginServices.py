from app.models.db import get_db_connection

def check_credentials(email,password):
    try:
        connection = get_db_connection()
        cursor = connection.cursor()

        query = "SELECT * FROM user WHERE email = %s and password = %s"
        cursor.execute(query, (email,password))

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


def get_user_role(email):
    try:
        connection = get_db_connection()
        cursor = connection.cursor()

        query = "SELECT * FROM relationships WHERE user_email = %s"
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