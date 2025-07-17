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
        connection.close()

def create_project(data):
    try:
        print(data)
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
         print("Error inserting project into DB:", e)
         
    finally:
        cursor.close()
        connection.close()

def edit_project(data):
    try:
        connection = get_db_connection()
        cursor = connection.cursor()

        update_query = """
                UPDATE project 
                SET 
                title = %s,
                description = %s
                WHERE owner_email = %s AND job_id = %s
            """
        
        cursor.execute(update_query, (
            data['title'],
            data['description'],
            data['owner_email'], 
            data['job_id']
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

        get_query = "Select * FROM Project WHERE deleted = 'No' ORDER BY created_at DESC"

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
            projects.append(project_dict)

        
        return projects
    except Exception as e:
        print("Error fetching data from DB: ",e)
    finally:
        cursor.close()
        connection.close()

def get_project_by_email_and_job_id(owner_email,job_id):
    try:
        connection = get_db_connection()
        cursor = connection.cursor()

        query = "SELECT * FROM project WHERE owner_email=%s and job_id = %s"
        cursor.execute(query, (owner_email,job_id))

        row = cursor.fetchone()

        if not row:
            print("No project found for job_id:", job_id)
            return None

        column_names = []
        for column in cursor.description:
            column_names.append(column[0])

        project = {}
        for index in range(len(column_names)):
            column_name = column_names[index]
            values = row[index]
            project[column_name] = values
        
        print(project,"check")
        return project
    except Exception as e:
        print("Error fetching data from DB: ",e)
    finally:
        cursor.close()
        connection.close()

def get_projects_by_email(email):
    try:
        connection = get_db_connection()
        cursor = connection.cursor()

        query = "SELECT * FROM project WHERE owner_email=%s "
        cursor.execute(query, (email,))

        rows = cursor.fetchall()

        if not rows:
            print("not found")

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
            projects.append(project_dict)

        
        return projects
    except Exception as e:
        print("Error fetching data from DB: ",e)
    finally:
        cursor.close()
        connection.close()


def delete_project(owner_email,job_id,deleted):
    try:
        connection = get_db_connection()
        cursor = connection.cursor()

        update_query = """
                UPDATE project
                SET
                    deleted = %s
                WHERE owner_email = %s and job_id = %s
            """
        
        cursor.execute(update_query, (
            deleted,
            owner_email,
            job_id
        ))
        connection.commit()
        return {'status':200}
    except Exception as e:
        print("Error deleting proposal into DB:", e)
        return {'status':500}
    finally:
        cursor.close()
        connection.close()



