"""Draws assets/language-map.svg from the languages of your public repositories."""
import html, json, os, urllib.request

USER = os.environ.get("GH_USER", "micheleotta")

def get(url):
    headers = {"Accept": "application/vnd.github+json"}
    if os.environ.get("GITHUB_TOKEN"):
        headers["Authorization"] = "Bearer " + os.environ["GITHUB_TOKEN"]
    with urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=30) as r:
        return json.load(r)

def languages():
    found, page = {}, 1
    while True:
        repos = get(f"https://api.github.com/users/{USER}/repos?type=owner&per_page=100&page={page}")
        for repo in repos:
            for lang in get(repo["languages_url"]):
                found.setdefault(lang, []).append(repo["name"])
        if len(repos) < 100:
            return found
        page += 1

petal="M0 0C-9 -6 -13 -18 -6 -24L0 -20L6 -24C13 -18 9 -6 0 0Z"
def flower(x,y,s,c):
    p=''.join(f'<path d="{petal}" transform="rotate({a})"/>' for a in range(0,360,72))
    dots=''.join(f'<circle cy="-7" r="1.3" transform="rotate({a})"/>' for a in range(36,396,72))
    return f'<g transform="translate({x} {y}) scale({s})"><g fill="{c}">{p}</g><circle r="4" fill="#e8578b"/><g fill="#a61e4d">{dots}</g></g>'

def draw(L):
    order=sorted(L,key=lambda k:(-len(L[k]),k))
    cols=[110,110,110]; cards=[]
    short=lambda n:{'Artificial-Intelligence-and-Machine-Learning-Tasks':'AI-and-ML-Tasks','Natural-Language-Processing-Tasks':'NLP-Tasks'}.get(n,n)
    for k in order:
        c=cols.index(min(cols)); y=cols[c]; h=76+22*len(L[k]); x=30+c*320
        cards.append((x,y,h,k)); cols[c]=y+h+26
    H=max(cols)+10
    s=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 {H}" role="img" aria-label="Map of the languages in Michele Otta\'s repositories"><rect width="1000" height="{H}" rx="24" fill="#fff0f6"/>'
    s+=f'<g font-family="Georgia,serif" text-anchor="middle"><text x="500" y="52" font-size="32" fill="#8a1c4a">Language blossom map</text><text x="500" y="80" font-size="15" font-style="italic" fill="#a8446a">{len(L)} languages across my public repositories, updated automatically</text></g>'
    for c in range(3):
        ys=[y for x,y,h,k in cards if x==30+c*320]
        s+=f'<path d="M{180+c*320} 96 C{150+c*320} {H*.35} {215+c*320} {H*.65} {180+c*320} {H-30}" fill="none" stroke="#c98a9c" stroke-width="4" stroke-linecap="round" stroke-dasharray="1 12"/>'
    fills=['#ff9ec0','#ffb3cc','#ffc9dc']
    for i,(x,y,h,k) in enumerate(cards):
        n=len(L[k])
        s+=f'<rect x="{x}" y="{y}" width="300" height="{h}" rx="20" fill="#fff" stroke="#f7b6cd" stroke-width="1.5"/>'
        s+=flower(x+38,y+34,.9+min(n,11)*.03,fills[i%3])
        s+=f'<g font-family="Verdana,sans-serif"><text x="{x+72}" y="{y+33}" font-size="18" font-weight="bold" fill="#8a1c4a">{html.escape(k)}</text><text x="{x+72}" y="{y+52}" font-size="12" fill="#a8446a">{n} {"repository" if n==1 else "repositories"}</text>'
        for j,r in enumerate(sorted(L[k])):
            yy=y+80+22*j
            s+=f'<circle cx="{x+38}" cy="{yy-4}" r="4" fill="#e64980"/><text x="{x+54}" y="{yy}" font-size="13" fill="#5c2a3c">{html.escape(short(r))}</text>'
        s+='</g>'
    return s + "</svg>"

if __name__ == "__main__":
    os.makedirs("assets", exist_ok=True)
    with open("assets/language-map.svg", "w", encoding="utf-8") as f:
        f.write(draw(languages()))