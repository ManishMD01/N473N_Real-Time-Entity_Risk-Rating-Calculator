# risk_scorer.py

import os
import psycopg2
from dotenv import load_dotenv

load_dotenv()

DB_HOST = os.getenv('DB_HOST')
DB_PORT = os.getenv('DB_PORT')
DB_USER = os.getenv('DB_USER')
DB_PASSWORD = os.getenv('DB_PASSWORD')
DB_NAME = os.getenv('DB_NAME')

def get_db_connection():
    """Establishes a connection to the PostgreSQL database."""
    return psycopg2.connect(
        host=DB_HOST,
        port=DB_PORT,
        user=DB_USER,
        password=DB_PASSWORD,
        dbname=DB_NAME
    )

def calculate_risk_scores():
    """
    Calculates the risk score for each financial entity based on predefined parameters.
    """
    conn = get_db_connection()
    cur = conn.cursor()

    try:
        # Get all financial entities
        cur.execute("SELECT id, country, sector FROM financial_entity")
        entities = cur.fetchall()

        for entity_id, country, sector in entities:
            # Get the country risk weight
            cur.execute(
                "SELECT weight FROM financial_entity_risk_rating_parameter WHERE parameter_name = 'country_risk' AND parameter_value = %s",
                (country,)
            )
            country_risk_row = cur.fetchone()
            country_risk = country_risk_row[0] if country_risk_row else 0

            # Get the sector risk weight
            cur.execute(
                "SELECT weight FROM financial_entity_risk_rating_parameter WHERE parameter_name = 'sector_risk' AND parameter_value = %s",
                (sector,)
            )
            sector_risk_row = cur.fetchone()
            sector_risk = sector_risk_row[0] if sector_risk_row else 0

            # Simple risk score calculation
            risk_score = (country_risk + sector_risk) / 2

            # Update the risk score in the database
            cur.execute(
                "UPDATE financial_entity SET risk_score = %s WHERE id = %s",
                (risk_score, entity_id)
            )

        conn.commit()
        print("Successfully calculated and updated risk scores.")

    except (Exception, psycopg2.DatabaseError) as error:
        print(f"Error calculating risk scores: {error}")
        conn.rollback()
    finally:
        if conn is not None:
            cur.close()
            conn.close()

if __name__ == '__main__':
    calculate_risk_scores()
