import json
from datetime import datetime

STUDENT_ID = "241ADB183" 
NAME = "Viacheslav"
LAST_NAME = "Pototskyi"

def load_flights(db_file="db.json"):
    with open(db_file, "r", encoding="utf-8") as f:
        return json.load(f)


def load_queries(query_file):
    with open(query_file, "r", encoding="utf-8") as f:
        data = json.load(f)

    # Always normalize to a list
    return data if isinstance(data, list) else [data]


def parse_dt(dt_str):
    try:
        return datetime.strptime(dt_str, "%Y-%m-%d %H:%M")
    except:
        return None


def matches_query(flight, query):

    # Exact matches: flight_id, origin, destination
    for field in ["flight_id", "origin", "destination"]:
        if field in query:
            if flight.get(field) != query[field]:
                return False

    # departure_datetime >= given
    if "departure_datetime" in query:
        q_dep = parse_dt(query["departure_datetime"])
        f_dep = parse_dt(flight["departure_datetime"])
        if not (q_dep and f_dep and f_dep >= q_dep):
            return False

    # arrival_datetime <= given
    if "arrival_datetime" in query:
        q_arr = parse_dt(query["arrival_datetime"])
        f_arr = parse_dt(flight["arrival_datetime"])
        if not (q_arr and f_arr and f_arr <= q_arr):
            return False

    # price <= given
    if "price" in query:
        try:
            if float(flight["price"]) > float(query["price"]):
                return False
        except:
            return False

    return True


def run_queries(query_file, db_file="db.json"):
    flights = load_flights(db_file)
    queries = load_queries(query_file)

    output = []

    for q in queries:
        matched = [f for f in flights if matches_query(f, q)]
        output.append({
            "query": q,
            "matches": matched
        })

    timestamp = datetime.now().strftime("%Y%m%d_%H%M")
    filename = f"response_{STUDENT_ID}_{NAME}_{LAST_NAME}_{timestamp}.json"

    with open(filename, "w", encoding="utf-8") as f:
        json.dump(output, f, indent=4)

    return filename
