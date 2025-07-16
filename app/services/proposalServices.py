from app.models.db import get_db_connection

def create_proposal(data):
    try:
        connection = get_db_connection()
        cursor = connection.cursor()

        insert_query = """
            INSERT INTO proposal (
                owner_email, job_id, date,content
            ) VALUES (%s, %s, %s,%s)
        """

        cursor.execute(insert_query, (
            data['owner_email'], data['job_id'], data['date'],data['content']
        ))
        connection.commit()

    except Exception as e:
         print("Error inserting skill into DB:", e)
         
    finally:
        cursor.close()
        connection.close()

def edit_proposal(data):
    try:
        connection = get_db_connection()
        cursor = connection.cursor()

        print(data)

        update_query = """
                UPDATE proposal
                SET
                    content = %s,
                    date = %s
                WHERE owner_email = %s and job_id = %s
            """
        
        cursor.execute(update_query, (
            data['content'],
            data['date'],
            data['owner_email'],
            data['job_id'],
        ))
        connection.commit()
    except Exception as e:
        print("Error updating proposal into DB:", e)
    finally:
        cursor.close()
        connection.close()

def get_proposals():
    try:
        connection = get_db_connection()
        cursor = connection.cursor()

        get_query = "Select * FROM proposal"

        cursor.execute(get_query)
        rows = cursor.fetchall()

        column_names = []
        for column in cursor.description:
            column_names.append(column[0])
        
        proposals = []

        for row in rows:
            proposal_dict = {}
            for index in range(len(column_names)):
                column_name = column_names[index]
                values = row[index]
                proposal_dict[column_name] = values
            proposals.append(proposal_dict)

        return proposals
    except Exception as e:
        print("Error fetching data from DB: ",e)
    finally:
        cursor.close()
        connection.close()

def get_proposal_by_email(owner_email,job_id):
    try:
        connection = get_db_connection()
        cursor = connection.cursor()

        query = "SELECT * FROM proposal  WHERE owner_email = %s and job_id = %s"
        cursor.execute(query, (owner_email,job_id))

        row = cursor.fetchone()

        column_names = []
        for column in cursor.description:
            column_names.append(column[0])

        proposal = {}
        for index in range(len(column_names)):
            column_name = column_names[index]
            values = row[index]
            proposal[column_name] = values

        return proposal
    
    except Exception as e:
        print("Error fetching data from DB: ",e)
    finally:
        cursor.close()
        connection.close()