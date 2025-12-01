import parser as parser
import api as api
import tabulate_data as tabulate
import utils as utils
from datetime import date, datetime

def main():
    # parse user input
    user_input = parser.parse_user_input()
    print("user input received is", str(user_input))

    # compute duration - start from and end to read repos
    start_from = utils.compute_duration(user_input["duration"])
    print(f"fetch repos between dates, {start_from} -> {date.today()}")

    # set gihub rest api parameters
    res_uri = "https://api.github.com/search/repositories"
    headers = {
        "Accept": "application/json",
        "User-Agent": "trending_repos_cli"
    }

    # github return 1000 repositories max
    github_max_limit = 1000
    page_count = 1000 / 100
    params_dict = {
        "q": f"is:public created:>{start_from}",
        #"per_page": 5,
        #"page": 1,
        "sort": "stars",
        "order": "desc"
    }
    
    # fetch guthub repos
    output_repos = api.fetch_github_repos(res_uri, headers, params_dict)
    print(f"repos found -> {len(output_repos)}")

    print("Note: description column in folloing table is truncated to 30 characters")
    tabulate.display_data_table(output_repos[:user_input["limit"]])

    # ensure user_input is squashed at end and new run starts with fresh input

if __name__ == "__main__":
    main()