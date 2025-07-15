from app.models.db import get_db_connection

def create_skill(data):
    try:
        connection = get_db_connection()
        cursor = connection.cursor()

        insert_query = """
            INSERT INTO skills_directory (
                skill_version, category, sub_category
            ) VALUES (%s, %s, %s)
        """

        cursor.execute(insert_query, (
            data['skill_version'], data['category'], data['sub_category']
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
                UPDATE skills_directory 
                SET skill_version = %s,
                    category = %s,
                    sub_category = %s
                WHERE skill_version = %s
            """
        
        cursor.execute(update_query, (
            data['skill_version'],    
            data['category'],
            data['sub_category'],
            data['old_skill_version']
        ))
        connection.commit()
    except Exception as e:
        print("Error updating skill into DB:", e)
    finally:
        cursor.close()
        connection.close()

def get_skills():
    try:
        connection = get_db_connection()
        cursor = connection.cursor()

        get_query = "Select * FROM skills_directory"

        cursor.execute(get_query)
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

def get_skill_by_version(skill):
    try:
        connection = get_db_connection()
        cursor = connection.cursor()

        query = "SELECT * FROM skills_directory  WHERE skill_version = %s"
        cursor.execute(query, (skill,))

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