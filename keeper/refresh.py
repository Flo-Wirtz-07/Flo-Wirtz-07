"""Update the profile from Bishal's public, authored commits. Standard library only."""
from datetime import datetime, time, timedelta, timezone
import json
import os
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import Request, urlopen

from draw import SIDES, profile, result

ROOT = Path(__file__).resolve().parents[1]
OWNER = 'Flo-Wirtz-07'
REPOS = ('My-Portfolio', 'Flo-Wirtz-07')
IST = timezone(timedelta(hours=5, minutes=30))
UTC = timezone.utc


def authored_commits(now):
    """Seven calendar days in India, including today. Count unique default-branch SHAs."""
    start = datetime.combine(now.astimezone(IST).date()-timedelta(days=6),time.min,IST)
    seen = set()
    headers = {'Accept':'application/vnd.github+json','User-Agent':'penalty-club'}
    if os.getenv('GITHUB_TOKEN'):
        headers['Authorization'] = 'Bearer '+os.environ['GITHUB_TOKEN']
    for repo in REPOS:
        for page in range(1,101):
            query = urlencode({
                'author':OWNER, 'since':start.astimezone(UTC).strftime('%Y-%m-%dT%H:%M:%SZ'),
                'until':now.astimezone(UTC).strftime('%Y-%m-%dT%H:%M:%SZ'),
                'per_page':100, 'page':page,
            })
            url = f'https://api.github.com/repos/{OWNER}/{repo}/commits?{query}'
            with urlopen(Request(url, headers=headers), timeout=20) as response:
                data = json.load(response)
            if not isinstance(data,list):
                raise ValueError('Expected a GitHub commit list')
            for row in data:
                author = (row.get('author') or {}).get('login','')
                when = datetime.fromisoformat(row['commit']['committer']['date'].replace('Z','+00:00'))
                if author.casefold()==OWNER.casefold() and start<=when<=now:
                    seen.add(row['sha'])
            if len(data)<100:
                break
        else:
            raise ValueError('Too many pages to count safely')
    return len(seen)


def period(today):
    start = today - timedelta(days=6)
    left = str(start.day) if start.month == today.month else f'{start.day} {start:%b}'
    return f'{left}–{today.day} {today:%b}'


def dives(today, count):
    # The first covered direction rotates daily. At 50% she can cover another spot.
    first = (today.toordinal()+1)%3-1
    covered = [first]
    if count>=25:
        covered.append((first+2)%3-1)
    return {shot:shot if shot in covered else first for shot in (-1,0,1)}


def generate(today,count):
    images = {}
    for theme in ('day','night'):
        day = theme=='day'
        for mobile in (False,True):
            suffix = '-mobile' if mobile else ''
            images[f'keeper/{theme}{suffix}.svg'] = profile(count,period(today),day,mobile)
        for shot,dive in dives(today,count).items():
            name = SIDES[shot+1]
            images[f'penalty/{name}-{theme}.svg'] = result(shot,dive,day)
    return images


if __name__=='__main__':
    now = datetime.now(IST)
    count = authored_commits(now)
    for name,svg in generate(now.date(), count).items():
        (ROOT/name).write_text(svg,encoding='utf-8')
    print(f'{count} authored commits for {period(now.date())} IST')
