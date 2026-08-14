"""
Program Name: Lab17_djgoblue-2.py
Author: Daniel Joo
Purpose: Uses GitHub API to find the most popular repositories for Java and plots them into a bar chart.
Starter Code: Based on the python_repos_visual.py tutorial code from Gabriel Walters.
"""
import requests
import plotly.express as ex

#Call the GitHub API
url="https://api.github.com/search/repositories"
url += "?q=language:java+sort:stars+stars:>10000"

headers = {"Accept": "application/vnd.github.v3+json"}
response = requests.get(url, headers=headers)
print(f"Status code: {response.status_code}")
response_dict = response.json()

print(f"Total Repo: {response_dict['total_count']}")
print(f"Complete results: {not response_dict['incomplete_results']}")

repo_dicts = response_dict['items']
print(f"Repositories returned: {len(repo_dicts)}")

# Lists to store data
repos, stars, hover_texts = [], [], []

for repo_dict in repo_dicts:
    repos.append(repo_dict['name'])
    stars.append(repo_dict['stargazers_count'])
    hover_texts.append(repo_dict['description'])

# Graph the data
title = "Most-Starred Java Projects on GitHub"
fig = ex.bar(x=repos, y=stars, title=title, labels={'x': 'Repository', 'y': 'Stars'},
             hover_name=hover_texts, color=stars, color_continuous_scale='Plasma')
 
fig.write_html('java_repos.html')