"""Render a 30-second local walkthrough. The profile itself never plays audio."""
import os, re, subprocess
from pathlib import Path
import markdown
from playwright.sync_api import sync_playwright

def inline(match):
    return Path(match[1]).read_text().replace('<svg ','<svg width="100%" ',1)

md=markdown.markdown(Path('README.md').read_text(),extensions=['tables'])
body=re.sub('<img [^>]*src="([^"]+)"[^>]*>',inline,md)
style="""<meta charset="utf-8"><style>
table{border-collapse:collapse;width:100%}
td,th{padding:7px 10px;border:1px solid #80808055;text-align:left}
th{font-size:15px}body{background:#0d1117;color:#e6edf3;margin:24px;font:18px/1.5 Arial}
a{color:#64b1ff;text-decoration:none}svg{display:block}
h2{border-bottom:1px solid #30363d;padding-bottom:8px;margin-top:30px}
li{margin-bottom:6px}</style>"""
with sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path=os.getenv('CHROME'))
    page=browser.new_page(viewport={'width':864,'height':1080})
    page.set_content(style+body)
    page.evaluate('window.clips=document.getAnimations();clips.forEach(a=>a.pause())')
    stops=page.evaluate("""() => {
      let headings=[...document.querySelectorAll('h2')], images=[...document.querySelectorAll('svg')];
      let top=elem=>elem.getBoundingClientRect().y-24;
      let end=document.documentElement.scrollHeight-innerHeight;
      return [0,top(headings[1]),top(headings[3]),top(images[3]),top(images[5]),top(headings[4]),end]
    }""")
    print(stops,flush=True)
    cmd='ffmpeg -loglevel error -y -f image2pipe -framerate 24 -i - -an -c:v libx264 -threads 4 -preset veryfast -crf 16 -pix_fmt yuv420p -movflags +faststart previews/Afterglow-Silent.mp4'
    proc=subprocess.Popen(cmd.split(),stdin=subprocess.PIPE)
    for i in range(720):
        t=i/24
        y=0
        for j,(start,length) in enumerate([(3.75,1.9),(6.875,1.65),(10.625,1.9),(14.375,1.9),(18.125,1.95),(22.5,2.55)]):
            f=min(1,max(0,(t-start)/length))
            y+=(stops[j+1]-stops[j])*f*f*(3-2*f)
        page.evaluate('([y,t])=>{scrollTo(0,y);clips.forEach(a=>a.currentTime=t)}',[y,1000*t+400])
        proc.stdin.write(page.screenshot(type='jpeg',quality=95))
    proc.stdin.close()
    assert proc.wait()==0
    browser.close()
