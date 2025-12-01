import parser as parser
import api as api
import tabulate_data as tabulate
import utils as utils
import math
import time
from datetime import date, datetime

def main():
    # parse user input
    user_input = parser.parse_user_input()
    #print("user input received is", str(user_input))

    # compute duration - start from and end to read repos
    start_from = utils.compute_duration(user_input["duration"])
    #print(f"fetch repos between dates, {start_from} -> {date.today()}")

    # required keys for output
    reqd_props = ['name', "description", "stargazers_count", "language"]
    
    # set gihub rest api parameters
    res_uri = "https://api.github.com/search/repositories"
    headers = {
        "Accept": "application/json",
        "User-Agent": "trending_repos_cli"
    }

    params_dict = {
        "q": f"is:public created:>{start_from}",
        "per_page": user_input["limit"],
        "page": 1,
        "sort": "stars",
        "order": "desc"
    }
    
    
    repo_data = api.fetch_github_repos(user_input, start_from, res_uri, headers, params_dict, reqd_props)

    if repo_data:
        page_cnt = repo_data[-1]["page"]
        per_page_repo_cnt = min(100, user_input["limit"])
        start_repo_num, end_repo_num = 1, per_page_repo_cnt

        for page in range(1, page_cnt + 1):
            print("Note: 'description' & 'name' column valuea are truncated for display purpose")
            tabulate.display_data_table(repo_data[start_repo_num:end_repo_num])
            start_repo_num, end_repo_num = end_repo_num + 1, min(100, len(repo_data) - 100)
        
    else:
        print(f"\n{"-"*50}\n{"Request unsuccessful.".upper()}\n{"-"*50}\n")        

if __name__ == "__main__":
    main()