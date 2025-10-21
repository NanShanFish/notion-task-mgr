import json
from datetime import datetime, timedelta
import re

def quit_with(s: str):
    print("Error:", s)
    exit(1)

def print_json(c: str):
    print(json.dumps(json.loads(c), indent=4, ensure_ascii=False))

def toISO8601(t: datetime):
    return t.isoformat() + "+08:00"

DATETIME_REGEX = re.compile(r'(\d{4}-)?(\d{1,2}-\d{1,2})( \d{1,2}:\d{2})?')
def parse_date_time(s: str):
    m = DATETIME_REGEX.match(s)
    if not m:
        raise Exception("time str format error")
    g = m.groups()
    year = g[0]
    date = g[1]
    time = g[2]
    if not year:
        year = f"{datetime.now().year}-"
    if not time:
        time = " 12:00"
    return datetime.strptime(f"{year}{date}{time}", "%Y-%m-%d %H:%M")

