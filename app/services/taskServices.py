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
                description,
                status
            ) VALUES (%s, %s, %s, %s, %s, %s, %s,%s,%s)
        """

        cursor.execute(insert_query, (
            data['owner_email'], data['job_id'], data['assigned_to_email'], data['created_datetime'],
            data['deadline_datetime'], data['completed_datetime'], data['priority'],data['description'],
            data['status']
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
        print(data)
        update_query = """
                UPDATE tasks 
                SET 
                assigned_to_email  = %s,
                deadline_datetime  = %s,
                completed_datetime  = %s,
                priority  = %s,
                description  = %s,
                status = %s
                WHERE owner_email = %s and job_id = %s and created_datetime = %s
            """
        
        cursor.execute(update_query, (
            data['assigned_to_email'], 
            data['deadline_datetime'], 
            data['completed_datetime'],
            data['priority'], 
            data['description'], 
            data['status'],
            data['owner_email'],
            data['job_id'],
            data['created_datetime']
            
            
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

        get_query = """Select t.owner_email, t.job_id, t.created_datetime, t.deadline_datetime, 
        t.status, t.priority, t.description, p.title , u.first_name, u.last_name
        FROM tasks t 
        JOIN project p on p.owner_email = t.owner_email and p.job_id = t.job_id 
        JOIN user u on u.email = t.assigned_to_email WHERE t.deleted = 'No' ORDER BY t.deadline_datetime  ASC """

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

        cursor.execute(get_query, (owner_email, job_id, created_datetime))

        row = cursor.fetchone()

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


def get_tasks_by_email(email):
    try:
        connection = get_db_connection()
        cursor = connection.cursor()

        get_query = "Select * FROM tasks where assigned_to_email = %s"

        cursor.execute(get_query,(email,))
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


def edit_status(data):
    try:
        connection = get_db_connection()
        cursor = connection.cursor()
        print(data)
        update_query = """
                UPDATE tasks 
                SET 
                completed_datetime  = %s,
                status = %s
                WHERE owner_email = %s and job_id = %s and created_datetime = %s
            """
        
        cursor.execute(update_query, (
            data['completed_datetime'],
            data['status'],
            data['owner_email'],
            data['job_id'],
            data['created_datetime']
            
            
        ))
        connection.commit()
    except Exception as e:
        print("Error updating user into DB:", e)
    finally:
        cursor.close()
        connection.close()


def get_tasks_per_project(owner_email,job_id):
    try:
        connection = get_db_connection()
        cursor = connection.cursor()

        get_query = """
            SELECT t.priority, t.description, t.status, t.deadline_datetime, p.title, u.first_name, u.last_name
            FROM tasks t 
            JOIN project p ON p.owner_email = t.owner_email AND p.job_id = t.job_id
            JOIN user u ON u.email = t.assigned_to_email
            WHERE t.owner_email = %s 
            AND t.job_id = %s 
            AND t.deleted = %s
            ORDER BY t.deadline_datetime ASC
            """
        cursor.execute(get_query,(owner_email,job_id,'No'))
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


def delete_task(owner_email, job_id, date):
    try:
        connection = get_db_connection()
        cursor = connection.cursor()
 
        update_query = """
                UPDATE tasks 
                SET 
                deleted='Yes'
                WHERE owner_email = %s and job_id = %s and created_datetime = %s
            """
        
        cursor.execute(update_query, (
           
            owner_email,
            job_id,
            date
            
            
        ))
        connection.commit()
    except Exception as e:
        print("Error updating user into DB:", e)
    finally:
        cursor.close()
        connection.close()