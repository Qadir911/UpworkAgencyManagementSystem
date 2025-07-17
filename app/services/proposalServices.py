from app.models.db import get_db_connection

def create_proposal(data):
    try:
        connection = get_db_connection()
        cursor = connection.cursor()

        insert_query = """
            INSERT INTO proposal (
                owner_email, job_id, date,content,acceptance_status,deleted
            ) VALUES (%s, %s, %s,%s,%s,%s)
        """

        cursor.execute(insert_query, (
            data['owner_email'], data['job_id'], data['date'],data['content'],data['acceptance_status'],'No'
        ))
        connection.commit()
        return {'status':200}
    except Exception as e:
        print("Error inserting proposal into DB:", e)
        return {'status':500}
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
                    date = %s,
                    acceptance_status = %s
                WHERE owner_email = %s and job_id = %s
            """
        
        cursor.execute(update_query, (
            data['content'],
            data['date'],
            data['acceptance_status'],
            data['owner_email'],
            data['job_id'],
        ))
        connection.commit()
        return {'status':200}
    except Exception as e:
        print("Error updating proposal into DB:", e)
        return {'status':500}
    finally:
        cursor.close()
        connection.close()

def get_proposals():
    try:
        connection = get_db_connection()
        cursor = connection.cursor()

        get_query = "Select p.owner_email, p.date, p.job_id,p.acceptance_status, j.title FROM proposal p Join Jobs j on p.job_id = j.job_id Where p.deleted = 'No' ORDER BY date DESC"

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

def get_proposal_by_email(owner_email,job_id,delcheck):
    try:
        connection = get_db_connection()
        cursor = connection.cursor()

        query = "SELECT * FROM proposal  WHERE owner_email = %s and job_id = %s and deleted = %s" 
        cursor.execute(query, (owner_email,job_id,delcheck))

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


def get_accepted_proposals(status):
    try:
        connection = get_db_connection()
        cursor = connection.cursor()

        get_query = "Select * FROM proposal Where acceptance_status = %s and deleted = 'No'"

        cursor.execute(get_query, (status,))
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
        print(proposals)
        return proposals
    except Exception as e:
        print("Error fetching data from DB: ",e)
    finally:
        cursor.close()
        connection.close()

def delete_proposal(owner_email,job_id,deleted):
    try:
        connection = get_db_connection()
        cursor = connection.cursor()

        update_query = """
                UPDATE proposal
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
