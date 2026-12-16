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
    for slug,*_ in projects:
        if slug not in index or not any(r['html_url']==ROOT+'/'+slug for r in repos):
            raise ValueError(slug)
    return dict(sorted(index.items()))

from art import hero, project, footer, history, stats

def render(index,days):
    files={'assets/signature.svg':hero(),'assets/history.svg':history(days),'assets/footer.svg':footer()}
    files['assets/stats.svg'],best,counts=stats(index,days)
    md=['![Shaaunak Pitale](assets/signature.svg)',
        '**Computer Engineering · Fr. CRCE ’28 · Mumbai, India**',
        '[LinkedIn](https://www.linkedin.com/in/shaaunak-pitale/) · [Email](mailto:shaaunakpitale@gmail.com) · [GitHub]('+ROOT+') · [Repositories]('+ROOT+'?tab=repositories)',
        '## About me',
        'Hey, I’m Shaaunak. I’m a Computer Engineering undergraduate working at the intersection of machine learning and full-stack systems.',
        'I train and evaluate models in Python, then build the interfaces and APIs around them in TypeScript and FastAPI. My favourite part is figuring out what happens when a model gets something wrong — in [AresAtlas](https://github.com/shaaunak/aresatlas), for example, I trace how a patch of misclassified terrain changes a rover’s route.',
        'I also like taking everyday software apart. I wanted to see what happens between typing a domain name and getting an IP address, so I built an iterative DNS tracer from the root hints down.',
        '## Education',
        '**Fr. Conceicao Rodrigues College of Engineering (Fr. CRCE), Mumbai**  \nB.E. in Computer Engineering · Class of 2028',
        '## Highlights',
        '- **13.13% → 1.77%** · Reduced expected calibration error in [RhythmScope](https://github.com/shaaunak/rhythmscope) using temperature scaling across 47,550 unseen-patient beats.\n- **100 test engines** · Compared GRU and LSTM remaining-useful-life forecasts across five runs in [AeroPulse](https://github.com/shaaunak/aeropulse) (15.29 cycles test RMSE).\n- **262 Mars images** · Measured how terrain segmentation uncertainty and misclassification alter A* and Dijkstra route costs in [AresAtlas](https://github.com/shaaunak/aresatlas).',
        '## Experience',
        '**Web Developer · V.M. Muslunkar & Sons Jewellers**  \nOctober 2026 – present · Building an editorial storefront where customers can filter products, browse galleries and send enquiries.',
        '## Featured projects']
    for slug,title,desc,stack in projects:
        if slug not in index:raise ValueError(slug)
        files[f'assets/{slug}.svg']=project(slug,title)
        md.append(f'[![{title}](assets/{slug}.svg)]({ROOT}/{slug})')
        md.append(f'**[{title}]({ROOT}/{slug})** · {stack}  \n{desc}')
    md+=['### More engineering projects',
        '- **[AgentBreak](https://github.com/shaaunak/agentbreak)** · Python · FastAPI · React — Autonomous red-teaming, counterfactual causal tracing and Wilson 95% CI defense verification for LLM agents.\n- **[ROLEPRINT (BitFrost)](https://github.com/shaaunak/bitfrost-roleprint)** · Next.js · FastAPI · HMAC-SHA256 — Task-aware runtime security gateway and intent firewall for autonomous agents (D3COY 1.0).\n- **[Nutri Lens](https://github.com/shaaunak/nutri-lens)** · Next.js · React Native · TypeScript — Food-label intelligence platform across web and Android.\n- **[AUMVERITY](https://github.com/shaaunak/aumverity-wealth-analytics)** · Python · FastAPI · PostgreSQL — Wealth analytics and asset movement reconciliation platform with line-item audit trails.',
        '[All repositories]('+ROOT+'?tab=repositories)',
        '## Skills & tech stack',
        '''| Area | What I use |
| --- | --- |
| Languages | Python, TypeScript, JavaScript, SQL |
| Machine learning | PyTorch, scikit-learn, CNNs, LSTMs, GRUs |
| Data analysis | NumPy, pandas, SciPy |
| AI & agents | Retrieval-augmented generation, LangGraph, MCP |
| Web & mobile | React, Next.js, React Native, FastAPI |
| Data & infrastructure | PostgreSQL, AWS, Terraform |
| Testing & automation | pytest, Vitest, Git, GitHub Actions |''',
        '## Currently exploring',
        '- **Model calibration & selective abstention** under distribution shift and noisy physiological or planetary inputs.\n- **Agentic security & causal tracing** — isolating which context tokens or tool calls cause multi-turn failures.\n- **Deterministic full-stack systems** that pair interactive 3D/SVG telemetry with reproducible Python backends.',
        '## GitHub analytics',
        f'![{len(index)} public, active, non-fork repositories. {sum(days.values())} contributions across {sum(n>0 for n in days.values())} days. Longest streak of {best} days.](assets/stats.svg)',
        f'Activity from **{min(days)}** to **{max(days)}**. The language bar counts [repositories by primary language](data/repositories.json), excluding forks, archived repos and unclassified projects.',
        '## Contributions',
        '[![Daily contributions by week. Open the calendar for exact counts.](assets/history.svg)](data/contributions.json)',
        '## Let’s connect',
        'If you’re building something in ML or full-stack development, [send me an email](mailto:shaaunakpitale@gmail.com) or [find me on LinkedIn](https://www.linkedin.com/in/shaaunak-pitale/).',
        '[How I made the animations](DESIGN.md)','![](assets/footer.svg)']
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
    for path,value in render(index,days).items():
        Path(path).write_text(value,encoding='utf-8')

if __name__=='__main__':
    main()
