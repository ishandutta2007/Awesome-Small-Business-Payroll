import requests

repos = ['horilla/horilla', 'openhrms/openhrms', 'bigcapital/bigcapital', 'solidtime/solidtime', 'policyengine/policyengine', 'openfisca/openfisca', 'docuseal/docuseal', 'gristlabs/grist']
for repo in repos:
    try:
        url = f'https://api.github.com/repos/{repo}'
        r = requests.get(url, timeout=10)
        print(f'{repo}: {r.status_code}')
        if r.status_code == 200:
            stars = r.json().get('stargazers_count', 0)
            print(f'  Stars: {stars}')
    except Exception as e:
        print(f'{repo}: ERROR {e}')