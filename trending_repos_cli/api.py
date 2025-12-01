import tabulate_data as td
import requests

def _execute_api_request(res_uri, headers, params_dict):
    # creating api request
    response = requests.get(url = res_uri, headers = headers, params = params_dict)

    if response.status_code == 200:
        print("request successful")
        return response    
    elif response.status_code == 400:
        print("request unsuccessful becaue of client errors")
        return False
    elif response.status_code == 500:
        print("request unsuccessful because of server errors")
        return False

def fetch_github_repos(res_uri, headers, params_dict):
    response = _execute_api_request(res_uri, headers, params_dict)
    if response:
        response_data = response.json()
        items_in_response = response_data['items']

        reqd_props = ['name', "description", "stargazers_count", "language"]

        output_repos = []

        # building list of dict, each dict represents one repo
        # trucates long descriptions to 30 chars
        for item in items_in_response:
            each_repo_dict = {}
            for key, value in item.items():
                if key in reqd_props:
                    clean_text = str(value).encode("ascii", "ignore").decode().strip()
                    if key == "description":                    
                        each_repo_dict[key] = clean_text[:30]
                    else:
                        each_repo_dict[key] = clean_text
            output_repos.append(each_repo_dict)
        
        return output_repos
    else:
        print("response not received or is empty")
        return []