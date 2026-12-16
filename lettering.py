"""Export only used lettering to path data. Pass a local Space Grotesk Bold font."""
import json,sys
from pathlib import Path
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
font=TTFont(sys.argv[1])
glyphs=font.getGlyphSet()
cmap=font.getBestCmap()
def outline(s):
    offset=0
    pen=SVGPathPen(glyphs)
    for c in s:
        glyph=glyphs[cmap[ord(c)]]
        glyph.draw(TransformPen(pen,(1,0,0,-1,offset,0)))
        offset+=glyph.width-28
    return offset+28,pen.getCommands()
titles=['Shaaunak','Pitale']+[p[1] for p in json.loads(Path('data/projects.json').read_text())]
Path('data/letters.json').write_text(json.dumps({s:outline(s) for s in titles}))
