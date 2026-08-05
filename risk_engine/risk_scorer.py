# risk_scorer.py

import os
import psycopg2
import numpy as np
from dotenv import load_dotenv

from . import market_data_client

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

def calculate_market_risk(symbol: str) -> float:
    """
    Calculates a market risk score based on stock price volatility.
    """
    historical_data = market_data_client.get_stock_market_data(symbol)
    if historical_data is None or len(historical_data) < 2:
        return None

    # Prevent division by zero if prices are 0
    with np.errstate(divide='ignore', invalid='ignore'):
        daily_returns = np.true_divide(np.diff(historical_data), historical_data[:-1])
        daily_returns[~np.isfinite(daily_returns)] = 0  # Replace NaNs and Infs with 0

    # Calculate volatility (standard deviation of daily returns)
    volatility = np.std(daily_returns)

    # Normalize volatility to a score from 0 to 100
    # We assume a volatility of 5% (0.05) is a high risk (100).
    # We cap the score at 100.
    market_risk_score = min((volatility / 0.05) * 100, 100)

    return market_risk_score

def calculate_risk_scores():
    """
    Calculates the risk score for each financial entity based on predefined parameters
    and stock market performance.
    """
    conn = get_db_connection()
    cur = conn.cursor()

    try:
        # Get all financial entities, including their ticker symbol
        cur.execute("SELECT id, country, sector, ticker_symbol FROM financial_entity")
        entities = cur.fetchall()

        for entity_id, country, sector, ticker_symbol in entities:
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

            # Calculate market risk
            market_risk = calculate_market_risk(ticker_symbol)

            # Calculate final risk score
            risk_components = [country_risk, sector_risk]
            if market_risk is not None:
                risk_components.append(market_risk)

            risk_score = sum(risk_components) / len(risk_components)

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
