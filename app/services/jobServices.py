from app.models.db import get_db_connection
import uuid
from datetime import date

def create_job(data):
    try:
        connection = get_db_connection()
        cursor = connection.cursor()

        insert_query = """
            INSERT INTO jobs (
                job_id,
                title,
                description,
                date_posted,
                skills_requested,
                expected_cost,
                expected_earning,
                client_rating,
                feasibility_score,
                link,
                status,
                acceptance_status,
                created_at,
                deleted,
                proposal_generated
            ) VALUES ( %s, %s, %s, %s, %s, %s, %s, %s,%s, %s, %s, %s, %s, %s, %s)
        """

        data['job_id'] = str(uuid.uuid4())
        data['expected_cost'] = float(data['expected_cost']) if data['expected_cost'] else None
        data['expected_earning'] = float(data['expected_earning']) if data['expected_earning'] else None
        data['client_rating'] = float(data['client_rating']) if data['client_rating'] else None
        data['feasibility_score'] = float(data['feasibility_score']) if data['feasibility_score'] else None


        cursor.execute(insert_query, (
            data['job_id'],data['title'], data['description'],
            data['date_posted'], 
            data['skills_requested'],
            data['expected_cost'], data['expected_earning'],
            data['client_rating'], data['feasibility_score'],
            data['link'],data['status'], data['acceptance_status'],
            data['created_at'],data['deleted'], data['proposal_generated']
        ))
        connection.commit()
        
    except Exception as e:
         print("Error inserting job into DB:", e)
         
    finally:
        cursor.close()
        connection.close()

def edit_job(data):
    try:
        connection = get_db_connection()
        cursor = connection.cursor()

        update_query = """
                UPDATE jobs
                SET 
                title = %s,
                description  = %s,
                date_posted  = %s,
                skills_requested  = %s,
                expected_cost  = %s,
                expected_earning  = %s,
                client_rating  = %s,
                feasibility_score  = %s,
                link = %s,
                status = %s,
                acceptance_status = %s
                WHERE job_id = %s
            """
        

        data['expected_cost'] = float(data['expected_cost']) if data['expected_cost'] else None
        data['expected_earning'] = float(data['expected_earning']) if data['expected_earning'] else None
        data['client_rating'] = float(data['client_rating']) if data['client_rating'] else None
        data['feasibility_score'] = float(data['feasibility_score']) if data['feasibility_score'] else None

        cursor.execute(update_query, (
            data['title'], data['description'],
            data['date_posted'],
            data['skills_requested'], 
            data['expected_cost'], data['expected_earning'],
            data['client_rating'], data['feasibility_score'],
            data['link'], data['status'], data['acceptance_status'],
            data['job_id']
        ))
        connection.commit()
    except Exception as e:
        print("Error updating job into DB:", e)
    finally:
        cursor.close()
        connection.close()


def edit_job_acceptance_status(job_id,acceptance_status):
    try:
        connection = get_db_connection()
        cursor = connection.cursor()

        update_query = """
                UPDATE jobs
                SET 
                acceptance_status = %s
                WHERE job_id = %s
            """
        
        cursor.execute(update_query, (
            acceptance_status,
            job_id
        ))
        connection.commit()
    except Exception as e:
        print("Error updating job into DB:", e)
    finally:
        cursor.close()
        connection.close()

def get_jobs():
    try:
        connection = get_db_connection()
        cursor = connection.cursor()

        get_query = "SELECT * FROM Jobs WHERE deleted = 'No' ORDER BY created_at DESC, feasibility_score ASC"

        cursor.execute(get_query)
        rows = cursor.fetchall()

        column_names = []
        for column in cursor.description:
            column_names.append(column[0])
        
        jobs = []

        for row in rows:
            job_dict = {}
            for index in range(len(column_names)):
                column_name = column_names[index]
                values = row[index]
                job_dict[column_name] = values
            jobs.append(job_dict)

        return jobs
    
    except Exception as e:
        print("Error fetching data from DB: ",e)
    finally:
        cursor.close()
        connection.close()

def get_job_by_id(id):
    try:
        connection = get_db_connection()
        cursor = connection.cursor()

        query = "SELECT * FROM jobs WHERE job_id = %s"
        cursor.execute(query, (id,))

        row = cursor.fetchone()

        if not row:
            return None

        column_names = []
        for column in cursor.description:
            column_names.append(column[0])

        job = {}
        for index in range(len(column_names)):
            column_name = column_names[index]
            values = row[index]
            job[column_name] = values

        return job
    except Exception as e:
        print("Error fetching data from DB: ",e)
    finally:
        cursor.close()
        connection.close()


def get_active_jobs():
    try:
        connection = get_db_connection()
        cursor = connection.cursor()

        get_query = "Select * FROM Jobs where status = %s"

        cursor.execute(get_query,('Active',))
        rows = cursor.fetchall()

        column_names = []
        for column in cursor.description:
            column_names.append(column[0])
        
        jobs = []

        for row in rows:
            job_dict = {}
            for index in range(len(column_names)):
                column_name = column_names[index]
                values = row[index]
                job_dict[column_name] = values
            jobs.append(job_dict)

        return jobs
    
    except Exception as e:
        print("Error fetching data from DB: ",e)
    finally:
        cursor.close()
        connection.close()


def save_filtered_jobs_to_db(filtered_jobs):
    print(f"Number of jobs to save: {len(filtered_jobs)}")
    for job in filtered_jobs:
        try:
            skills = job.get('skills_required', [])
            if not isinstance(skills, list):
                skills = [skills]
            skills_requested = ', '.join(skills)

            job_data = {
                'job_id': str(uuid.uuid4()),
                'title': job.get('title', ''),
                'description': job.get('job_description', ''),
                'date_posted': job.get('date_posted') or None,   
                'skills_requested': skills_requested,
                'expected_earning': parse_budget(job.get('max_budget', '')),
                'expected_cost': None, 
                'client_rating': job.get('client_rating_threshold', 0),
                'feasibility_score': job.get('feasibility_score', 0),
                'link': job.get('link',''),
                'status': 'Active',
                'acceptance_status' : 'Pending',
                'deleted': 'No',
                'proposal_generated':'No',
                'created_at':date.today()
            }
            create_job(job_data)
            print(f"Inserted job: {job_data['title']}")
        except Exception as e:
            print(f"Failed to insert job {job.get('title', '')}: {e}")

def parse_budget(budget_str):
    if not budget_str:
        return None
    try:
        budget_str = budget_str.replace('$', '').replace(',', '').replace('+', '').strip()
        if '-' in budget_str:
            parts = budget_str.split('-')
            nums=[]
            for p in parts:
                if p.strip().isdigit():
                    nums.append(float(p.strip()))
            if nums:
                return max(nums)
            else:
                return None
        else:
            return float(budget_str)
    except Exception:
        return None


def delete_job(id):
    try:
        connection = get_db_connection()
        cursor = connection.cursor()

        update_query = """
                UPDATE jobs
                SET 
                deleted = %s
                WHERE job_id = %s
            """
    
        cursor.execute(update_query, (
            'Yes',
            id
        ))
        connection.commit()
    except Exception as e:
        print("Error updating job into DB:", e)
    finally:
        cursor.close()
        connection.close()


def set_proposal_status(job_id,status):
    try:
        connection = get_db_connection()
        cursor = connection.cursor()

        update_query = """
                UPDATE jobs
                SET 
                proposal_generated = %s
                WHERE job_id = %s
            """
        

        cursor.execute(update_query, (
           status,
           job_id

        ))
        connection.commit()
    except Exception as e:
        print("Error updating job into DB:", e)
    finally:
        cursor.close()
        connection.close()

