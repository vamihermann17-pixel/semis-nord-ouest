"""Build the reference list (Wiley/RMetS author-date style) from Crossref metadata."""
import json, urllib.request, urllib.parse, io, sys, html, re
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")
DOIS = """10.3390/agronomy13010167 10.3390/cli3020416 10.1002/joc.712 10.1007/s00704-025-05462-7
10.5194/essd-5-71-2013 10.1111/j.2517-6161.1995.tb02031.x 10.1175/jcli-d-12-00730.1 10.1175/jcli3884.1
10.4314/jab.v130i1.7 10.1016/b978-0-12-815998-9.00007-5 10.1002/qj.3244 10.1002/2016jd025428
10.1175/jcli-d-15-0265.1 10.1038/sdata.2015.66 10.1007/s00704-023-04593-z 10.5194/hess-16-3383-2012
10.1016/s0022-1694(97)00125-x 10.3389/fsufs.2019.00021 10.3389/fclim.2023.1185754 10.3390/hydrology10050104
10.3389/fclim.2026.1793665 10.1016/j.ejrh.2023.101409 10.1016/j.jhydrol.2008.11.030 10.1175/jcli-d-11-00157.1
10.1175/1520-0493(1983)111<0046:sfsaid>2.0.co;2 10.1175/jhm-d-21-0161.1 10.1002/2015gl065765 10.1038/sdata.2017.63
10.2307/1907187 10.1016/j.agrformet.2011.05.018 10.1007/s00704-025-05471-6 10.1016/j.jaridenv.2005.03.004
10.1002/joc.5530 10.2307/2346729 10.5194/soil-7-217-2021 10.1002/joc.4309 10.1016/j.jhydrol.2019.124412
10.2136/sssaj2005.0117 10.1002/joc.1287 10.1007/s00704-013-0860-x 10.1080/01621459.1968.10480934
10.1016/0168-1923(88)90039-1 10.21105/joss.01035 10.1029/2010jd014532 10.1002/joc.3370010107
10.3390/su141610410 10.1175/bams-87-10-1355 10.1175/bams-d-15-00267.1""".split()
out = []
for d in DOIS:
    u = "https://api.crossref.org/works/" + urllib.parse.quote(d, safe="")
    m = json.load(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "refcheck/1.0"}), timeout=60))["message"]
    au = m.get("author", [])
    names = []
    for a in au:
        if "family" in a:
            ini = "".join(p[0] + "." for p in re.split(r"[\s\-]+", a.get("given", "")) if p)
            names.append(f"{a['family']}, {ini}".strip().rstrip(","))
        elif "name" in a:
            names.append(a["name"])
    if len(names) > 1:
        auth = ", ".join(names[:-1]) + " and " + names[-1]
    else:
        auth = names[0] if names else "[NO AUTHOR]"
    yr = (m.get("published-print") or m.get("published-online") or m.get("issued"))["date-parts"][0][0]
    title = html.unescape(re.sub("<[^>]+>", "", (m.get("title") or [""])[0])).strip()
    cont = (m.get("container-title") or [""])[0]
    vol, iss, pg = m.get("volume", ""), m.get("issue", ""), m.get("page", "") or m.get("article-number", "")
    upd = [x.get("type") for x in m.get("updated-by", [])] if m.get("updated-by") else []
    s = f"{auth} ({yr}) {title}. *{cont}*"
    if vol: s += f", {vol}"
    if iss: s += f"({iss})"
    if pg: s += f", {pg.replace('-', '–')}"
    s += f". https://doi.org/{d}"
    out.append((names[0].split(",")[0] if names else "", yr, s, m.get("type"), upd))
out.sort(key=lambda x: (x[0].lower(), x[1]))
json.dump(out, open("refs_crossref.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0)
for o in out: print(o[1], o[3], o[4], "|", o[2][:160])
