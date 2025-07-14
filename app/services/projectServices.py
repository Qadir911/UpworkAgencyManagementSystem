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