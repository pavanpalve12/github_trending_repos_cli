from datetime import date, datetime, timedelta
from dateutil.relativedelta import relativedelta

def compute_duration(duration_flag):
    today = date.today()
    start_from = None

    # computing start_from (to fetch repos from this date)
    if duration_flag == "day":
        start_from = today - timedelta(days = 1)
    elif duration_flag == "week":
        start_from = today - timedelta(weeks = 1)
    elif duration_flag == "month":
        start_from = today - relativedelta(months = 1)
    elif duration_flag == "year":
        start_from = today - relativedelta(years = 1)
    else:
        print("Invalid duration flag")    

    return start_from