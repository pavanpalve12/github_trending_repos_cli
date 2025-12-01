from trending_repos_cli import parser as parser
from trending_repos_cli import api as api
import pytest
import sys

# test case 1 -> valid user input
def test_parser_valid(monkeypatch, capsys):
    monkeypatch.setattr("sys.argv", ["cli.py", "-d", "day", "-l", "5", "-v"])
    user_input = parser.parse_user_input()
    
    # duration: -d --duration similarly others
    assert user_input["duration"] == "day", "invalid input for duration"
    assert user_input["limit"] == 5, "invalid input for limit"
    assert user_input["verbose"] is True, "invalid input for verbose"

def test_parser_defaults(monkeypatch, capsys):
    monkeypatch.setattr("sys.argv", ["cli.py"])
    user_input = parser.parse_user_input()
    assert user_input["duration"] == "week", "invalid input for duration"
    assert user_input["limit"] == 10, "invalid input for limit"
    assert user_input["verbose"] is False, "invalid input for verbose"

@pytest.mark.parametrize(
    "argv, expected_text", 
    [
        (["cli.py", "-d", "days"], "invalid choice"),
        (["cli.py", "-l", "notanint"], "invalid int value"),
        (["cli.py", "-v", "extra"], "unrecognized arguments"),
        (["cli.py", "--durations", "day"], "unrecognized arguments"),
        (["cli.py", "--limt", "10"], "unrecognized arguments"),
        (["cli.py", "--verbs", "False"], "unrecognized arguments")
    ]
)
def test_parser_invalids(monkeypatch, capsys, argv, expected_text):
    # invalid inputs
    monkeypatch.setattr("sys.argv", argv)

    with pytest.raises(SystemExit):
        parser.parse_user_input()
    
    captured = capsys.readouterr()
    out = (captured.err + captured.out).lower()
    assert expected_text in out


# test case 4 -> calculation duration window is correct
def test_duration_window():
    pass

# test case 5 -> repos received are from correct date range
def test_repos_received_date_range():
    pass

# test case 6 -> respos received are in descending order of stars
def test_repos_received_order():
    pass
