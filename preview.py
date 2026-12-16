import os
from pathlib import Path
import markdown
from playwright.sync_api import sync_playwright

root=Path.cwd()
(root/"previews").mkdir(exist_ok=True)
body=markdown.markdown(Path('README.md').read_text(),extensions=['tables'])
with sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path=os.getenv('CHROME'),args=['--no-sandbox'])
    for theme in ['light','dark']:
        for width in [900,375]:
            page=browser.new_page(viewport=dict(width=width,height=800),color_scheme=theme,reduced_motion='reduce')
            path=root/'preview.html'
            path.write_text("""<meta charset=utf-8><style>table{border-collapse:collapse;width:100%}td,th{padding:7px 10px;border:1px solid #80808055;text-align:left}th{font-size:14px}
body{margin:20px;font:16px/1.5 Arial;color:#1f2328}img{width:100%;display:block}a{color:#0969da;text-decoration:none}
h2{border-bottom:1px solid #8886;padding-bottom:7px}h3{margin-top:30px}
@media(prefers-color-scheme:dark){body{background:#0d1117;color:#f0f6fc}a{color:#58a6ff}}
</style>"""+body)
            page.goto(path.as_uri())
            assert page.evaluate('document.body.scrollWidth<=innerWidth && [...document.images].every(i=>i.naturalWidth>0)')
            page.wait_for_timeout(200)
            page.screenshot(path=f'previews/{theme}-{width}.png',full_page=True)
            path.unlink()
    page.emulate_media(reduced_motion='no-preference')
    page.goto((root/'assets/signature.svg').as_uri())
    assert page.evaluate('document.getAnimations().length')>20
    page.wait_for_timeout(300)
    assert page.evaluate('document.getAnimations().length')>20
    browser.close()

with sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path=os.getenv('CHROME'))
    page=browser.new_page(viewport=dict(width=640,height=320))
    for asset in sorted(Path('assets').glob('*.svg')):
        page.goto(asset.resolve().as_uri())
        first=page.screenshot()
        page.wait_for_timeout(760)
        assert first!=page.screenshot(),asset
        page.emulate_media(reduced_motion='reduce')
        assert page.evaluate('document.getAnimations().length')==0
        page.emulate_media(reduced_motion='no-preference')
        print(asset,'motion OK')
    browser.close()
