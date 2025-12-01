<h1 align = "center">
    GitHub Trending Repositories - CLI Based Tool
    <a href = "https://github.com/pavanpalve12">
        <img src = "https://github.com/pavanpalve12/github_trending_repos_cli/blob/2b125a9ac737502d039d345b0c89705123a96a38/dev_logo.png" alt = "Logo", width = "40", height = "40" align = "left">
    </a>
</h1> 
<a href="https://roadmap.sh/projects/github-trending-cli" target="_blank">
  <img src="https://github.com/pavanpalve12/github_trending_repos_cli/blob/2b125a9ac737502d039d345b0c89705123a96a38/demo_script/trending_repos_cli_demo.gif" 
    alt="Preview"
    width="800" 
    height="400"
  >
</a>
---
# Description
> A lightweight CLI that retrieves **trending public repositories** using the GitHub REST API. Supports duration filters (day, week, month, year), result limits, sorting by stars, JSON parsing, and clean terminal output. Built with robust error handling and modular architecture for easy extension.

---

# 📍 Roadmap Project URL   

[roadmap.sh -github-trending-cli](https://roadmap.sh/projects/github-trending-cli)

---
# 📍 Solution URL

[github_trending_repos_cli](https://github.com/pavanpalve12/github_trending_repos_cli)

---
# GitHub Trending CLI

## 📌 Problem Statement

Develop a command-line interface (CLI) tool that retrieves and displays trending public GitHub repositories. The tool should interact with the GitHub REST API, compute trending ranges based on user-selected durations, and present results in a clean, readable format.

Users must be able to filter repositories by duration (day, week, month, year) and control how many results are shown. The CLI must validate inputs, handle API errors gracefully, parse JSON responses, and sort repositories by star count. The solution should be simple, reliable, and extensible for future enhancements.

---

## ✅ Requirements

* Use GitHub REST API `/search/repositories` endpoint
* No authentication required for public repos (optional token for rate limits)
* Support CLI flags:

  * `--duration` (day | week | month | year)
  * `--limit` (integer)
* Calculate date filters based on duration
* Parse JSON and extract required fields
* Sort by star count (descending)
* Display clean, readable output
* Handle user input errors & API failures
* Modular and extensible code structure

---

## 🧩 Core Features

* Command-line argument parsing
* GitHub API integration
* JSON parsing and safe field extraction
* Duration → date calculation
* Sorting and filtering logic
* Pretty output formatting
* Error handling for:

  * Invalid inputs
  * HTTP errors
  * Rate limits
  * JSON parsing issues

---

## 💡 Examples

Fetch weekly trending repositories:

```bash
trending-repos --duration week --limit 10
```

Fetch monthly trending repositories:

```bash
trending-repos --duration month --limit 20
```

Fetch all public repositories (no trending filter):

```bash
trending-repos --limit 50
```

---

## 🚀 Project Features (High-Level)

* **Input Parser** – Reads and validates CLI arguments
* **Date Engine** – Computes `created:>YYYY-MM-DD` filter
* **API Module** – Builds query, handles pagination & errors
* **JSON Parser** – Safely extracts fields from GitHub response
* **Sorter** – Orders repos by stars (descending)
* **Output Renderer** – Displays results in clean table/list
* **Error Manager** – Handles GitHub rate limits and invalid responses

---

## 🔄 Project Workflow

1. User provides input → duration & limit
2. CLI validates input
3. Duration converted to date filter
4. API request constructed and executed
5. JSON parsed into structured data
6. Items sorted by star count
7. Output rendered to terminal
8. Errors surfaced clearly when encountered

---

## 🧾 Meta

Pavan Palve:
- [GitHub](https://github.com/pavanpalve12)
- [Email](mailto:pavanpalve12@gmail.com)

Distributed under the XYZ license. See `LICENSE` for more information.

---

## 🤝 Contributing

1. Fork it [github_trending_repos_cli](https://github.com/pavanpalve12/github_trending_repos_cli)
2. Create your feature branch (`git checkout -b feature/add-new-command`)
3. Commit your changes (`git commit -am 'Add new command'`)
4. Push to the branch (`git push origin feature/add-new-command`)
5. Create a new Pull Request

---
