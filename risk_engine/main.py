# main.py

import os
import psycopg2
from dotenv import load_dotenv

import permid_client
import risk_scorer

load_dotenv()

DB_HOST = os.getenv('DB_HOST')
DB_PORT = os.getenv('DB_PORT')
DB_USER = os.getenv('DB_USER')
DB_PASSWORD = os.getenv('DB_PASSWORD')
DB_NAME = os.getenv('DB_NAME')

def main():
    """Main function to run the risk generation engine."""
    conn = None
    try:
        # Establish database connection
        conn = psycopg2.connect(
            host=DB_HOST,
            port=DB_PORT,
            user=DB_USER,
            password=DB_PASSWORD,
            dbname=DB_NAME
        )
        cur = conn.cursor()

        # 1. Link PermIDs to financial entities
        cur.execute("SELECT id, name FROM financial_entity")
        entities = cur.fetchall()

        for entity_id, entity_name in entities:
            permid = permid_client.get_permid(entity_name)
            if permid:
                # Check if the entity is already linked
                cur.execute("SELECT 1 FROM financial_entity_linked WHERE entity_id = %s", (entity_id,))
                if cur.fetchone() is None:
                    cur.execute(
                        "INSERT INTO financial_entity_linked (entity_id, permid) VALUES (%s, %s)",
                        (entity_id, permid)
                    )
        conn.commit()
        print("Finished linking PermIDs to financial entities.")

        # 2. Calculate and update risk scores
        risk_scorer.calculate_risk_scores()

        print("\nRisk Generation Engine has completed successfully.")
        print("You can now check the 'financial_entity' table for the updated risk scores.")

    except (Exception, psycopg2.DatabaseError) as error:
        print(f"Error running the Risk Generation Engine: {error}")
        if conn:
            conn.rollback()
    finally:
        if conn:
            cur.close()
            conn.close()

if __name__ == '__main__':
    # Before running, make sure your database is set up.
    # You can use the schema.sql file to create the tables.
    # Example using psql:
    # psql -h localhost -U youruser -d yourdbname -f schema.sql
    main()

    main()
