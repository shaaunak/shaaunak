"""Rebuild locally with Python 3.11+. Run from repository root."""
import json, re, sys
from pathlib import Path
from datetime import date, timedelta
from urllib.request import Request, urlopen
from xml.etree import ElementTree as ET
from math import atan, sin, cos, pi, exp

ROOT = 'https://github.com/shaaunak'
API = 'https://api.github.com/users/shaaunak'
projects = json.loads(Path('data/projects.json').read_text())

more=json.loads(Path("data/more.json").read_text())

def get(url):
    with urlopen(Request(url, headers={'User-Agent':'shaaunak-profile','Accept-Language':'en'}), timeout=35) as response:
        return response.read().decode()

def calendar(html):
    cells = re.findall(r'data-date="([\d-]+)"[^>]* id="([^"]+)"',html)
    tips = dict(re.findall(r'<tool-tip [^>]*for="([^"]+)"[^>]*>(No|[\d,]+) contributions? on ',html))
    days = {d:0 if tips[k]=='No' else int(tips[k].replace(',','')) for d,k in sorted(cells)}
    if len(days)<350 or len(days)!=len(cells):
        raise ValueError('Incomplete calendar')
    start = date.fromisoformat(min(days))
    for i,d in enumerate(days):
        if str(start+timedelta(days=i))!=d:
            raise ValueError('Calendar gap')
    return days

def discover(fetch=get):
    user=json.loads(fetch(API))
    repos=[]
    for page in range(1,101):
        batch=json.loads(fetch(f'{API}/repos?per_page=100&sort=updated&page={page}'))
        repos.extend(batch)
        if len(batch)<100:
            break
    if user['id']!=203886206 or len(repos)!=user['public_repos']:
        raise ValueError('Unexpected account or missing page')
    index={r['name']:r['language'] for r in repos if not r['fork'] and not r['archived']}
    for slug,*_ in projects + more:
        if slug not in index or not any(r['html_url']==ROOT+'/'+slug for r in repos):
            raise ValueError(slug)
    return dict(sorted(index.items()))

from art import hero, project, history, stats, footer

def render(index,days):
    files = {'assets/signature.svg': hero(), 'assets/footer.svg': footer()}
    md = [
        '![Shaaunak Pitale · ML engineering and full stack · Alpine railway at dusk](assets/signature.svg)',
        "**Computer Engineering, Fr. CRCE '28, Mumbai, ML + full-stack**",
        '[GitHub](' + ROOT + ') · [Repositories](' + ROOT + '?tab=repositories) · [Email](mailto:shaaunakpitale@gmail.com)',
        '## About me',
        'I train models in Python and build web apps around them. I like seeing where a prediction changes a decision. In AresAtlas, I can trace a detour in a rover’s route back to a misclassified patch of ground.',
        '## Education',
        '**B.Tech in Computer Engineering · Class of 2028**',
        'Fr. Conceicao Rodrigues College of Engineering (Fr. CRCE), Mumbai',
        '## Highlights',
        '- **RhythmScope** · I reduced expected calibration error from **13.13%** to **1.77%** with temperature scaling.\n- **AeroPulse** · I compared GRU and LSTM forecasts and built a 3D engine viewer.\n- **AresAtlas** · I tested how adding a cost for uncertain terrain changed a simulated rover’s route.',
        '## Experience',
        '**Web Developer · V.M. Muslunkar & Sons Jewellers** · October 2026 – present',
        'I’m building a storefront where customers can filter products, browse galleries and send enquiries.',
        '## Featured projects']
    for row in projects + more:
        slug, title, outcome, stack = row
        if slug not in index:
            raise ValueError(slug)
        if row == more[0]:
            md.append('## More projects')
        url = ROOT + '/' + slug
        if row in projects:
            files[f'assets/{slug}.svg'] = project(slug, title)
            md.append(f'[![View {title} source on GitHub](assets/{slug}.svg)]({url})')
        md.extend([f'**[{title}]({url})** · {stack}', outcome])
    md += ['[All repositories]('+ROOT+'?tab=repositories)',
        '## Skills & tech stack',
        '''| Area | What I use |
| --- | --- |
| Languages | Python, TypeScript, JavaScript, SQL |
| Machine learning | PyTorch, scikit-learn, CNNs, LSTMs, GRUs |
| Data analysis | NumPy, pandas, SciPy |
| AI & agents | Retrieval-augmented generation, LangGraph, MCP |
| Web & APIs | React, Next.js, FastAPI |
| Data & infrastructure | PostgreSQL, AWS, Terraform |
| Testing & automation | pytest, Git, GitHub Actions |''',
        '## Currently exploring',
        'I’m exploring when an ECG classifier should abstain, how to trace failures across several agent turns and how to reproduce a model’s decisions in a web interface.']
    if json.loads(Path('data/settings.json').read_text())['show_analytics']:
        card, best, counts = stats(index, days)
        files['assets/stats.svg'] = card
        files['assets/history.svg'] = history(days)
        md.extend(['## GitHub analytics',
                   f'![{len(index)} public non-fork repositories excluding archives, {sum(days.values())} contributions, {sum(n>0 for n in days.values())} active days and a {best}-day best streak](assets/stats.svg)',
                   f'{min(days)} to {max(days)} · [Daily counts](data/contributions.json) · [Primary languages](data/repositories.json)',
                   '## Contributions',
                   '[![Daily contributions by week, Sunday to Saturday. Open for exact daily counts.](assets/history.svg)](data/contributions.json)'])
    md.extend(['## Let’s connect',
               '[Email me](mailto:shaaunakpitale@gmail.com) · [How this profile works](DESIGN.md)', '![Spinning vinyl record and animated equalizer](assets/footer.svg)'])
    files['README.md']='\n\n'.join(md)+'\n'
    for key,obj in [('repositories',index),('contributions',days)]:
        files[f'data/{key}.json']=json.dumps(obj,indent=2)+'\n'
    for k,v in files.items():
        if k.endswith('.svg'):ET.fromstring(v)
    return files

def main():
    if '--refresh' in sys.argv:
        index=discover()
        days=calendar(get('https://github.com/users/shaaunak/contributions'))
        if max(days)<max(json.loads(Path('data/contributions.json').read_text())):
            raise ValueError('Stale response')
    else:
        index,days=[json.loads(Path(f'data/{key}.json').read_text()) for key in ('repositories','contributions')]
    generated = render(index,days)
    if not json.loads(Path("data/settings.json").read_text())["show_analytics"]:
        for name in ("stats", "history"):
            Path(f"assets/{name}.svg").unlink(missing_ok=True)
    for path,value in generated.items():
        Path(path).write_text(value,encoding='utf-8')

if __name__=='__main__':
    main()
