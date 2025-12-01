from datetime import date, datetime, timedelta
from dateutil.relativedelta import relativedelta
import requests
from trending_repos_cli import tabulate_data as tabulate

def compute_duration(duration_flag) -> date:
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

def print_verbose_info(user_input, start_from, params_dict, response, repo_count) -> None:
    req = response.request

    keys = [
        "user_inputs", "duration window", "request params", 
        "request url", "request headers", "request method", "request body",
        "response status code", "repo count"
    ]
    values = [
        user_input, f"{start_from} <---> {date.today()}", params_dict,
        req.url, req.headers, req.method, req.body,
        response.status_code, repo_count
    ]

    verbose_output_dict = dict(zip(keys, values))
    if user_input["verbose"]:
        print(f"\n{"-"*40} {"verbose output".upper()} {"-"*40}")
        for idx, (key, value) in enumerate(verbose_output_dict.items()):
            if isinstance(value, dict) or isinstance(value, requests.structures.CaseInsensitiveDict):
                print(f"{idx + 1} -> {key},")
                for k, v in value.items():
                    print(f"\t{k:<15} : {v}")
            else:
                if value is not None and isinstance(value, str) and len(value) > 50:
                    break_str = f"{value[:70]}\n{' ' * (len(str(key))+7)}{value[70:]}"
                    print(f"{idx + 1} -> {key:<2}: {break_str}")
                else:
                    print(f"{idx + 1} -> {key:<2}: {value}")
        print(f"{"-"*(82 + len("verbose output"))}\n")

def interpret_http_status_code(status_code) -> str:
    HTTP_ERROR_MESSAGES = {
        400: "Bad Request – Your query parameters are not valid.",
        401: "Unauthorized – Authentication required or token is invalid.",
        403: "Forbidden – You may be rate-limited or lack permission.",
        404: "Not Found – The requested resource does not exist.",
        405: "Method Not Allowed – Wrong HTTP method used for this endpoint.",
        409: "Conflict – The request could not be completed due to a conflict.",
        410: "Gone – This endpoint or resource is no longer available.",
        422: "Unprocessable Entity – Your query is syntactically correct but invalid (e.g., bad GitHub search query).",
        429: "Too Many Requests – You have hit the rate limit. Try again later.",

        500: "Internal Server Error – GitHub’s servers encountered a problem.",
        502: "Bad Gateway – GitHub’s upstream server returned an invalid response.",
        503: "Service Unavailable – GitHub is temporarily down or overloaded.",
        504: "Gateway Timeout – GitHub took too long to respond.",
    }

    return HTTP_ERROR_MESSAGES.get(status_code, "unexpected error occurred")
    
