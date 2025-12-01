Output trending_repos_cli_demo.gif

Set Shell "bash"
Set FontFamily "Menlo"
Set FontSize 16
Set LineHeight 1.2
Set Padding 14
Set Width 1100
Set Height 600
Set WindowBar Colorful
Set TypingSpeed 80ms

Require "python3"

# help
Type "python3 -m cli --help"  Sleep 300ms Enter Sleep 3s
Type "clear" Sleep 100ms Enter Sleep 200ms

# defaults 
Type "python3 -m cli"  Sleep 300ms Enter Sleep 3s
Type "clear" Sleep 100ms Enter Sleep 200ms

# duration day
Type "python3 -m cli --duration day --limit 10 --verbose"  Sleep 300ms Enter Sleep 1s
Type "python3 -m cli -d day -l 10 -v" Sleep 300ms Enter Sleep 3s
Type "clear" Sleep 100ms Enter Sleep 200ms

# duration week
Type "python3 -m cli --duration week --limit 10 --verbose" Sleep 300ms Enter Sleep 1s
Type "python3 -m cli -d week -l 10 -v" Sleep 300ms Enter Sleep 3s
Type "clear" Sleep 100ms Enter Sleep 200ms

# duration month
Type "python3 -m cli --duration month --limit 10 --verbose" Sleep 300ms Enter Sleep 1s
Type "python3 -m cli -d month -l 10 -v" Sleep 300ms Enter Sleep 3s
Type "clear" Sleep 100ms Enter Sleep 200ms

# duration year
Type "python3 -m cli --duration year --limit 10 --verbose" Sleep 300ms Enter Sleep 1s
Type "python3 -m cli -d year -l 10 -v" Sleep 300ms Enter Sleep 3s
Type "clear" Sleep 100ms Enter Sleep 200ms

Sleep 5s
