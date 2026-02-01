# flights_data.py
# Data Access Layer (DAL) for flight queries
# All queries are safe from SQL injection via parameterized queries

from sqlalchemy import create_engine, text

# -----------------------------
# Database connection
# -----------------------------
DATABASE_URL = "sqlite:///data/flights.sqlite3"  # Adjust path if needed
engine = create_engine(DATABASE_URL)


QUERY_FLIGHT_BY_ID = """
SELECT flights.*, airlines.airline, flights.ID as FLIGHT_ID,
       flights.DEPARTURE_DELAY as DELAY
FROM flights
JOIN airlines ON flights.airline = airlines.id
WHERE flights.ID = :id
"""

QUERY_FLIGHTS_BY_DATE = """
SELECT flights.*, airlines.airline, flights.ID as FLIGHT_ID,
       flights.DEPARTURE_DELAY as DELAY
FROM flights
JOIN airlines ON flights.airline = airlines.id
WHERE flights.DAY = :day AND flights.MONTH = :month AND flights.YEAR = :year
"""

QUERY_DELAYED_BY_AIRLINE = """
SELECT flights.*, airlines.airline, flights.ID as FLIGHT_ID,
       flights.DEPARTURE_DELAY as DELAY
FROM flights
JOIN airlines ON flights.airline = airlines.id
WHERE airlines.airline LIKE :airline AND flights.DEPARTURE_DELAY >= 20
"""

QUERY_DELAYED_BY_AIRPORT = """
SELECT flights.*, airlines.airline, flights.ID as FLIGHT_ID,
       flights.DEPARTURE_DELAY as DELAY
FROM flights
JOIN airlines ON flights.airline = airlines.id
WHERE flights.ORIGIN_AIRPORT = :airport AND flights.DEPARTURE_DELAY >= 20
"""


def execute_query(query, params=None):
    """
    Executes a SQL query safely using parameterized queries.
    Returns a list of dictionary-like results.
    If there is an error, prints it and returns an empty list.
    """
    try:
        with engine.connect() as conn:
            if params:
                result = conn.execute(text(query), params)
            else:
                result = conn.execute(text(query))
            return result.fetchall()
    except Exception as e:
        print("Query error:", e)
        return []


def get_flight_by_id(flight_id):
    params = {'id': flight_id}
    return execute_query(QUERY_FLIGHT_BY_ID, params)

def get_flights_by_date(day, month, year):
    params = {'day': day, 'month': month, 'year': year}
    return execute_query(QUERY_FLIGHTS_BY_DATE, params)

def get_delayed_flights_by_airline(airline):
    params = {'airline': f"%{airline}%"}  # Use % for partial match
    return execute_query(QUERY_DELAYED_BY_AIRLINE, params)

def get_delayed_flights_by_airport(airport):
    params = {'airport': airport.upper()}  # Ensure IATA uppercase
    return execute_query(QUERY_DELAYED_BY_AIRPORT, params)
