-- schema.sql

-- Drop tables if they exist to start fresh
DROP TABLE IF EXISTS financial_entity_linked;
DROP TABLE IF EXISTS financial_entity_risk_rating_parameter;
DROP TABLE IF EXISTS financial_entity;

-- Table for financial entities
CREATE TABLE financial_entity (
    id SERIAL PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    country VARCHAR(255),
    sector VARCHAR(255),
    market_cap BIGINT,
    risk_score FLOAT,
    ticker_symbol VARCHAR(20)
);

-- Table for risk rating parameters
CREATE TABLE financial_entity_risk_rating_parameter (
    id SERIAL PRIMARY KEY,
    parameter_name VARCHAR(255) NOT NULL,
    parameter_value VARCHAR(255) NOT NULL,
    weight FLOAT NOT NULL
);

-- Linking table for financial entities and PermIDs
CREATE TABLE financial_entity_linked (
    entity_id INT PRIMARY KEY,
    permid VARCHAR(255) NOT NULL,
    FOREIGN KEY (entity_id) REFERENCES financial_entity(id)
);

-- Insert some sample financial entities
INSERT INTO financial_entity (name, country, sector, market_cap, ticker_symbol) VALUES
('Apple Inc.', 'USA', 'Technology', 2000000000000, 'AAPL'),
('HSBC Holdings plc', 'UK', 'Financials', 100000000000, 'HSBC'),
('Toyota Motor Corporation', 'Japan', 'Automotive', 250000000000, 'TM');

-- Insert some sample risk rating parameters
-- For simplicity, we'll assign risk based on the country
INSERT INTO financial_entity_risk_rating_parameter (parameter_name, parameter_value, weight) VALUES
('country_risk', 'USA', 20),
('country_risk', 'UK', 40),
('country_risk', 'Japan', 30),
('sector_risk', 'Technology', 30),
('sector_risk', 'Financials', 50),
('sector_risk', 'Automotive', 40);
