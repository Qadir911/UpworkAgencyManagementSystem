from app.models.db import get_db_connection

def get_project_by_job_id(job_id):
    try:
        connection = get_db_connection()
        cursor = connection.cursor()

        query = "SELECT * FROM project WHERE job_id = %s"
        cursor.execute(query, (job_id,))

        row = cursor.fetchone()

        column_names = []
        for column in cursor.description:
            column_names.append(column[0])

        project = {}
        for index in range(len(column_names)):
            column_name = column_names[index]
            values = row[index]
            project[column_name] = values

        return project
    except Exception as e:
        print("Error fetching data from DB: ",e)
    finally:
        cursor.close()
        connection.close()from app.models.db import get_db_connection
import traceback

def create_project(data):
    try:
        connection = get_db_connection()
        cursor = connection.cursor()

        insert_query = """
            INSERT INTO project (
                owner_email, job_id, title, description, created_at
            ) VALUES (%s, %s, %s, %s, %s)
        """

        cursor.execute(insert_query, (
            data['owner_email'], data['job_id'], data['title'], data['description'], data['created_at']
        ))
        connection.commit()
        
    except Exception as e:
         print("Error inserting user into DB:", e)
         
    finally:
        cursor.close()
        connection.close()

def edit_project(data):
    try:
        connection = get_db_connection()
        cursor = connection.cursor()

        update_query = """
                UPDATE user 
                SET owner_email = %s,
                job_id = %s,
                title = %s,
                description = %s,
                created_at = %s,
            """
        
        cursor.execute(update_query, (
            data['owner_email'], 
            data['job_id'], 
            data['title'],
            data['description'],
            data['created_at'] 
        ))
        connection.commit()
    except Exception as e:
        print("Error updating user into DB:", e)
    finally:
        cursor.close()
        connection.close()

def get_projects():
    try:
        connection = get_db_connection()
        cursor = connection.cursor()

        get_query = "Select * FROM Project"

        cursor.execute(get_query)
        rows = cursor.fetchall()

        column_names = []
        for column in cursor.description:
            column_names.append(column[0])
        
        projects = []

        for row in rows:
            project_dict = {}
            for index in range(len(column_names)):
                column_name = column_names[index]
                values = row[index]
                project_dict[column_name] = values
            users.append(project_dict)

        print(projects)
        return projects
    except Exception as e:
        print("Error fetching data from DB: ",e)
    finally:
        cursor.close()
        connection.close()