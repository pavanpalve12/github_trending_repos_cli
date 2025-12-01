import argparse

def _build_parser():
    parser = argparse.ArgumentParser(
        prog = "trending-repos",
        usage = (
            "trending-repos\n"
            "  [--duration <day|week|month|year>]\n"
            "  [--limit <N>]\n"
            "  [--verbose]"
        ),
        description = (
            "A command-line tool to fetch trending GitHub repositories based on\n"
            "a specified time window and display them in a readable format.\n"
        ),
        epilog = (
            "Examples:\n"
            "  1. trending-repos --duration week\n"
            "  2. trending-repos --duration month --limit 20\n"
            "  3. trending-repos -d day -l 5 -v\n"
        ),
        formatter_class = argparse.RawTextHelpFormatter
    )

    parser.add_argument(
        "--duration", "-d",
        dest = "duration",
        choices = ["day", "week", "month", "year"],
        default = "week",
        help = "time window to fetch trending repositories"
    )

    parser.add_argument(
        "--limit", "-l",
        dest = "limit",
        type = int,
        default = 10,
        help = "number of repositories to display"
    )

    parser.add_argument(
        "--verbose", "-v",
        action = "store_true",
        help = "show detailed request and debug information.",
        default = False
    )

    return parser

def parse_user_input():
    try:
        parser = _build_parser()
        args = parser.parse_args()
        user_input_dict = vars(args)
    except SystemExit:
        print(f"\n{"-"*50}\n{"Incorrect user input provided.".upper()}\n{"-"*50}\n")
        parser.print_help()
        exit(1)
    else:
        return user_input_dict
