from app.models.db import get_db_connection
import traceback

def create_task(data):
    try:
        connection = get_db_connection()
        cursor = connection.cursor()

        insert_query = """
            INSERT INTO tasks (
                owner_email,    
                job_id,
                assigned_to_email,
                created_datetime,
                deadline_datetime,
                completed_datetime,
                priority,
                description
            ) VALUES (%s, %s, %s, %s, %s, %s, %s,%s)
        """

        cursor.execute(insert_query, (
            data['owner_email'], data['job_id'], data['assigned_to_email'], data['created_datetime'],
            data['deadline_datetime'], data['completed_datetime'], data['priority'],data['description']
        ))
        connection.commit()
        
    except Exception as e:
         print("Error inserting user into DB:", e)
         
    finally:
        cursor.close()
        connection.close()

def edit_task(data):
    try:
        connection = get_db_connection()
        cursor = connection.cursor()

        update_query = """
                UPDATE tasks 
                SET 
                owner_email  = %s,    
                job_id  = %s,
                assigned_to_email  = %s,
                deadline_datetime  = %s,
                completed_datetime  = %s,
                priority  = %s,
                description  = %s
                WHERE owner_email = %s and job_id = %s and created_datetime = %s
            """
        
        cursor.execute(update_query, (
            data['owner_email'], 
            data['job_id'], 
            data['assigned_to_email'], 
            data['deadline_datetime'], 
            data['completed_datetime'],
            data['priority'], 
            data['description'], 
            data['original_owner_email'], 
            data['original_job_id'],
            data['original_created_datetime'],
            
        ))
        connection.commit()
    except Exception as e:
        print("Error updating user into DB:", e)
    finally:
        cursor.close()
        connection.close()

def get_tasks():
    try:
        connection = get_db_connection()
        cursor = connection.cursor()

        get_query = "Select * FROM tasks"

        cursor.execute(get_query)
        rows = cursor.fetchall()

        column_names = []
        for column in cursor.description:
            column_names.append(column[0])
        
        tasks = []

        for row in rows:
            task_dict = {}
            for index in range(len(column_names)):
                column_name = column_names[index]
                values = row[index]
                task_dict[column_name] = values
            tasks.append(task_dict)

        return tasks
    except Exception as e:
        print("Error fetching data from DB: ",e)
    finally:
        cursor.close()
        connection.close()

def get_task(owner_email, job_id,created_datetime):
    try:
        connection = get_db_connection()
        cursor = connection.cursor()

        get_query = "Select * FROM tasks WHERE owner_email=%s and job_id = %s and created_datetime = %s"

        cursor.execute(get_query)
        row = cursor.fetchall()

        column_names = []
        for column in cursor.description:
            column_names.append(column[0])
        

        task_dict = {}
        for index in range(len(column_names)):
            column_name = column_names[index]
            values = row[index]
            task_dict[column_name] = values

        return task_dict
    except Exception as e:
        print("Error fetching data from DB: ",e)
    finally:
        cursor.close()
        connection.close()