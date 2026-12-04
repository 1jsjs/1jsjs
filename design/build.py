"""Rebuild the profile images from live public data. Run by .github/workflows/profile.yml.
Standard library only. Needs GH_TOKEN (the Action's own token is enough: it only reads public data)."""
import json, os, sys, urllib.request, datetime
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import scenes

LOGIN = '1jsjs'
QUERY = """query($login:String!,$from:DateTime!){user(login:$login){
  name bio location company followers{totalCount} pullRequests{totalCount}
  repositories(ownerAffiliations:OWNER,privacy:PUBLIC,isFork:false,first:100,orderBy:{field:PUSHED_AT,direction:DESC}){
    totalCount nodes{name stargazerCount primaryLanguage{name color}
      defaultBranchRef{target{... on Commit{history(first:6){nodes{messageHeadline committedDate author{user{login}}}}}}}}}
  year:contributionsCollection(from:$from){totalCommitContributions contributionCalendar{totalContributions}}
  recent:contributionsCollection{contributionCalendar{weeks{contributionDays{date contributionCount weekday}}}}}}"""

def github():
    now = datetime.datetime.now(datetime.timezone.utc)
    body = json.dumps({'query': QUERY, 'variables': {'login': LOGIN, 'from': f'{now.year}-01-01T00:00:00Z'}}).encode()
    req = urllib.request.Request('https://api.github.com/graphql', body,
                                 {'Authorization': 'bearer ' + os.environ['GH_TOKEN'], 'User-Agent': 'profile-build'})
    u = json.load(urllib.request.urlopen(req, timeout=30))['data']['user']
    repos = u['repositories']['nodes']
    commits = []
    for r in repos:
        if r['name'] == LOGIN or not r['defaultBranchRef']: continue          # skip this profile repo
        for n in r['defaultBranchRef']['target']['history']['nodes']:
            a = (n['author'] or {}).get('user') or {}
            if a.get('login') == LOGIN: commits.append((n['committedDate'], r['name'], n['messageHeadline']))
    commits.sort(reverse=True)
    langs = {}
    for r in repos:
        l = r['primaryLanguage']
        if l: langs.setdefault(l['name'], [0, l['color'] or '#9198a1'])[0] += 1
    langs = sorted(langs.items(), key=lambda kv: -kv[1][0])
    weeks = []
    for w in u['recent']['contributionCalendar']['weeks']:
        row = [None]*7
        for dday in w['contributionDays']: row[dday['weekday']] = dday['contributionCount']
        weeks.append(row)
    days = [n for w in weeks for n in w if n is not None]
    best = cur = 0
    for n in days:
        cur = cur + 1 if n else 0; best = max(best, cur)
    tail = days[:-1] if days and days[-1] == 0 else days                      # today may not have a commit yet
    streak = 0
    for n in reversed(tail):
        if not n: break
        streak += 1
    return dict(name=u['name'], bio=u['bio'], location=u['location'], company=u['company'],
                followers=u['followers']['totalCount'], repos=u['repositories']['totalCount'], prs=u['pullRequests']['totalCount'],
                stars=sum(r['stargazerCount'] for r in repos), commits_year=u['year']['totalCommitContributions'],
                year_total=u['year']['contributionCalendar']['totalContributions'],
                commits=[(r, m) for _, r, m in commits[:8]], languages=[(k, v[1]) for k, v in langs],
                weeks=weeks, streak=streak, best_streak=best)

def weather():
    """Current weather in Seoul from Open-Meteo (no key). Falls back to clear."""
    try:
        url = 'https://api.open-meteo.com/v1/forecast?latitude=37.57&longitude=126.98&current=weather_code'
        code = json.load(urllib.request.urlopen(url, timeout=15))['current']['weather_code']
    except Exception:
        return 'clear'
    if code in (0, 1): return 'clear'
    if code in (71, 73, 75, 77, 85, 86): return 'snow'
    if code >= 51: return 'rain'
    return 'cloudy'

if __name__ == '__main__':
    d = github(); d['weather'] = weather()
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets', 'pixel')
    os.makedirs(out, exist_ok=True)
    scenes.render_all(out, d)
    print(json.dumps({k: v for k, v in d.items() if k != 'weeks'}, ensure_ascii=False, indent=1))
