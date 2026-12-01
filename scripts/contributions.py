"""Render public GitHub contribution calendar as a spectral 8-bit map."""
import json, os, urllib.request
from pathlib import Path
from xml.sax.saxutils import escape
ROOT = Path(__file__).resolve().parents[1]

def render(weeks=None, total=None):
    palette = ['#21172e','#492368','#7835aa','#ab55ec','#e1a0ff']
    levels = {'NONE':0,'FIRST_QUARTILE':1,'SECOND_QUARTILE':2,'THIRD_QUARTILE':3,'FOURTH_QUARTILE':4}
    out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 210" role="img" aria-label="Mapa espectral de contribuições">','<rect width="960" height="210" rx="8" fill="#0d0914"/>','<path d="M12 36V12H36 M924 12H948V36 M12 174V198H36 M924 198H948V174" stroke="#a855f7" stroke-width="3" fill="none"/>','<g font-family="monospace" fill="#d8b4fe"><text x="32" y="29" font-size="15">MAPA ESPECTRAL // CONTRIBUIÇÕES</text>']
    out.append(f'<text x="928" y="29" text-anchor="end" font-size="12">{total if total is not None else "--"} contribuições</text></g>')
    if weeks is None:
        out.append('<text x="480" y="94" text-anchor="middle" font-family="monospace" font-size="15" fill="#e9d5ff">Aguardando a primeira invocação do GitHub Actions.</text>')
    else:
        for i, week in enumerate(weeks):
            for day in week['contributionDays']:
                x,y=30+i*17,45+day['weekday']*17
                out.append(f'<rect x="{x}" y="{y}" width="13" height="13" fill="{palette[levels[day["contributionLevel"]]]}"><title>{escape(day["date"])}: {day["contributionCount"]} contribuições</title></rect>')
    # Spirit moves along the calendar, without altering the real data.
    out.append('<g><animateTransform attributeName="transform" type="translate" values="32 171; 450 163; 900 171; 450 163; 32 171" dur="14s" repeatCount="indefinite"/><path d="M4 0H16V4H20V20H16V16H12V20H8V16H4V20H0V4H4Z" fill="#c77dff"/><path d="M4 6H8V10H4ZM12 6H16V10H12Z" fill="#160b24"/><rect x="-8" y="8" width="3" height="3" fill="#a855f7"/></g>')
    for i,c in enumerate(palette): out.append(f'<rect x="{720+i*17}" y="185" width="13" height="13" fill="{c}"/>')
    out.append('<g font-family="monospace" font-size="10" fill="#d8b4fe"><text x="708" y="195" text-anchor="end">Menos</text><text x="813" y="195">Mais</text></g></svg>')
    (ROOT/'assets/contributions.svg').write_text('\n'.join(out),encoding='utf-8')

if __name__ == '__main__':
    if not os.getenv('GITHUB_TOKEN'): render()
    else:
        query='query($login:String!){user(login:$login){contributionsCollection{contributionCalendar{totalContributions weeks{contributionDays{date weekday contributionCount contributionLevel}}}}}}'
        req=urllib.request.Request('https://api.github.com/graphql',data=json.dumps({'query':query,'variables':{'login':'JohnMcArt'}}).encode(),headers={'Authorization':'Bearer '+os.environ['GITHUB_TOKEN'],'Content-Type':'application/json','User-Agent':'JohnMcArt-profile'},method='POST')
        with urllib.request.urlopen(req,timeout=45) as response: result=json.load(response)
        if result.get('errors'): raise RuntimeError(result['errors'])
        calendar=result['data']['user']['contributionsCollection']['contributionCalendar']
        render(calendar['weeks'],calendar['totalContributions'])
