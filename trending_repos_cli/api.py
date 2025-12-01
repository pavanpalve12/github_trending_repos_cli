from trending_repos_cli import tabulate_data as td
from trending_repos_cli import utils as utils
import sys
import math
import time
import requests

def _execute_api_request(res_uri, headers, params_dict) -> requests.Response:
    # creating api request
    try:
        response = requests.get(url = res_uri, headers = headers, params = params_dict, timeout = 10)
    except requests.exceptions.Timeout:
        print("Error: Request timed out.")
        sys.exit(1)
    except requests.exceptions.ConnectionError:
        print("Error: Network connection failed.")
        sys.exit(1)    
    
    if response.status_code == 200:
        response_data = response.json()
        items_in_response = response_data['items']
        return items_in_response, response
    else:
        print(utils.interpret_http_status_code(response.status_code))
        sys.exit(1)        

def _format_repo_data(repo_items, reqd_props) -> list:
    repo_data = []

    # dict comprehension 
    # for each repo (item) in repo list (items_in_response)
    # create a dict {key: value against key} such that key is in reqd output cols
    # clean the text received from github - remove anything other than ascii chars

    for idx, item in enumerate(repo_items, start = 1): 
        temp = {
                key: str(item.get(key)).encode("ascii", "ignore").decode().strip()[:30]\
                if key == "description" and item.get(key)\
                else str(item.get(key)).encode("ascii", "ignore").decode().strip()[:20]
                for key in reqd_props
        }
        temp["num"] = f"{idx:03d}"
        repo_data.append(temp)
    return repo_data

def fetch_github_repos(user_input, start_from, res_uri, headers, params_dict, reqd_props) -> list:    
    # pagination 
    collected_repos = []
    per_page = min(100, user_input["limit"])
    pages_reqd = math.ceil(user_input["limit"] / per_page) #ex: limit = 150, ceil(150/100) -> 2
    gh_max_pages = 1000 // per_page #github has max limit 1000 items in response
    pages_to_fetch = min(pages_reqd, gh_max_pages)


    for page in range(1, pages_to_fetch + 1):
        params_dict["per_page"] = per_page
        params_dict["page"] = page

        # execute get method
        repo_items, response = _execute_api_request(res_uri, headers, params_dict)    
        
        if repo_items:
            repo_data = _format_repo_data(repo_items, reqd_props)

            if user_input["verbose"]:
                utils.print_verbose_info(user_input, start_from, params_dict, response, len(repo_data))        

            for repo in repo_data:
                repo["page"] = page

            collected_repos.extend(repo_data)

            # break if user display limit is reached
            if len(collected_repos) >= user_input["limit"]:
                break

            # delay: time gap between apin calls
            time.sleep(0.05)

    if collected_repos:
        key_order = ["page", "num"] + reqd_props
        reordered = [
            {key: repo.get(key) for key in key_order}
            for repo in collected_repos[:user_input["limit"]]
        ]
        return reordered
    else:
        return []
        
