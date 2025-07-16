from app.models.db import get_db_connection

def create_rule(data):
    try:
        connection = get_db_connection()
        cursor = connection.cursor()

        insert_query = """
            INSERT INTO budget_rules (
                client_rating_threshold,
                connects,
                min_hourly_rate,
                max_budget,
                category,
                client_type,
                status,
                billing_type,
                expected_by,
                expertise_level,
                client_payment_verification,
                client_payment_history,
                skills_required
            ) VALUES (%s, %s, %s,%s, %s, %s,%s,%s,%s, %s, %s,%s,%s)
        """

        cursor.execute(insert_query, (
            data['client_rating_threshold'], 
            data['connects'],
            data['min_hourly_rate'],
            data['max_budget'], 
            data['category'],
            data['client_type'],
            data['status'],
            data['billing_type'],
            data['expected_by'] if data['expected_by'] else None,
            data['expertise_level'],
            data['client_payment_verification'], 
            data['client_payment_history'],
            data['skills_required']
            
        ))
        connection.commit()

    except Exception as e:
         print("Error inserting rule into DB:", e)
         
    finally:
        cursor.close()
        connection.close()

def edit_rule(data,rule_id):
    try:
        connection = get_db_connection()
        cursor = connection.cursor()

        print(data)

        update_query = """
                UPDATE budget_rules 
                SET
                client_rating_threshold = %s,
                connects = %s,
                min_hourly_rate = %s,
                max_budget = %s,
                category = %s,
                client_type = %s,
                status = %s,
                billing_type = %s,
                expected_by = %s,
                expertise_level = %s,
                client_payment_verification = %s,
                client_payment_history = %s,
                skills_required = %s
                WHERE rule_id = %s
            """
        print(data)
        cursor.execute(update_query, (
            data['client_rating_threshold'], 
            data['connects'],
            data['min_hourly_rate'],
            data['max_budget'], 
            data['category'],
            data['client_type'],
            data['status'],
            data['billing_type'],
             data['expected_by'] if data['expected_by'] else None,
            data['expertise_level'],
            data['client_payment_verification'], 
            data['client_payment_history'],
            data['skills_required'],
            rule_id
        ))
        connection.commit()
    except Exception as e:
        print("Error updating skill into DB:", e)
    finally:
        cursor.close()
        connection.close()

def get_rules():
    try:
        connection = get_db_connection()
        cursor = connection.cursor()

        get_query = "Select * FROM budget_rules"

        cursor.execute(get_query)
        rows = cursor.fetchall()

        column_names = []
        for column in cursor.description:
            column_names.append(column[0])
        
        rules = []

        for row in rows:
            rule_dict = {}
            for index in range(len(column_names)):
                column_name = column_names[index]
                values = row[index]
                rule_dict[column_name] = values
            rules.append(rule_dict)

        return rules
    
    except Exception as e:
        print("Error fetching data from DB: ",e)
    finally:
        cursor.close()
        connection.close()

def get_rule_by_id(id):
    try:
        connection = get_db_connection()
        cursor = connection.cursor()

        query = "SELECT * FROM budget_rules WHERE rule_id = %s"
        cursor.execute(query, (id,))

        row = cursor.fetchone()

        column_names = []
        for column in cursor.description:
            column_names.append(column[0])

        rule = {}
        for index in range(len(column_names)):
            column_name = column_names[index]
            values = row[index]
            rule[column_name] = values

        return rule
    except Exception as e:
        print("Error fetching data from DB: ",e)
    finally:
        cursor.close()
        connection.close()



def get_rule_by_status(status):
    try:
        connection = get_db_connection()
        cursor = connection.cursor()

        query = "SELECT * FROM budget_rules WHERE status = %s"
        cursor.execute(query, (status,))

        rows = cursor.fetchall()

        column_names = []
        for column in cursor.description:
            column_names.append(column[0])

        rules = []

        for row in rows:
            rules_dict = {}
            for index in range(len(column_names)):
                column_name = column_names[index]
                values = row[index]
                rules_dict[column_name] = values
            rules.append(rules_dict)

        print(rules)
        return rules
    except Exception as e:
        print("Error fetching data from DB: ",e)
    finally:
        cursor.close()
        connection.close()