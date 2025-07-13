from app.models.db import get_db_connection

def create_skill(data):
    try:
        connection = get_db_connection()
        cursor = connection.cursor()

        insert_query = """
            INSERT INTO user_skills (
                email, skill_version, proficiency
            ) VALUES (%s, %s, %s)
        """

        cursor.execute(insert_query, (
            data['email'], data['skill_version'], data['proficiency']
        ))
        connection.commit()

    except Exception as e:
         print("Error inserting skill into DB:", e)
         
    finally:
        cursor.close()
        connection.close()

def edit_skill(data):
    try:
        connection = get_db_connection()
        cursor = connection.cursor()

        print(data)

        update_query = """
                UPDATE user_skills 
                SET skill_version = %s,
                    proficiency = %s
                WHERE skill_version = %s and email = %s
            """
        
        cursor.execute(update_query, ( 
            data['skill_version'],
            data['proficiency'],
            data['skill_version'],
            data['email']
        ))
        connection.commit()
    except Exception as e:
        print("Error updating skill into DB:", e)
    finally:
        cursor.close()
        connection.close()


def get_skill_by_email(email):
    try:
        connection = get_db_connection()
        cursor = connection.cursor()

        query = "SELECT * FROM user_skills  WHERE email = %s"
        cursor.execute(query, (email,))

        rows = cursor.fetchall()

        column_names = []
        for column in cursor.description:
            column_names.append(column[0])

        skills = []
        for row in rows:
            skill_dict = {}
            for index in range(len(column_names)):
                column_name = column_names[index]
                values = row[index]
                skill_dict[column_name] = values
            skills.append(skill_dict)

        return skills
    
    except Exception as e:
        print("Error fetching data from DB: ",e)
    finally:
        cursor.close()
        connection.close()

def get_skill_by_email_and_version(email,version):
    try:
        connection = get_db_connection()
        cursor = connection.cursor()

        query = "SELECT * FROM user_skills  WHERE email = %s and skill_version = %s"
        cursor.execute(query, (email,version))

        row = cursor.fetchone()

        column_names = []
        for column in cursor.description:
            column_names.append(column[0])

        skill = {}
    
        for index in range(len(column_names)):
            column_name = column_names[index]
            values = row[index]
            skill[column_name] = values

        return skill
    
    except Exception as e:
        print("Error fetching data from DB: ",e)
    finally:
        cursor.close()
        connection.close()