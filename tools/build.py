"""python tools/build.py  ->  index.html (standard library, fontTools+brotli)"""
import html, os, sys
os.chdir(os.path.dirname(os.path.abspath(__file__)))
import art, city, urmat
COUNTER = 's05/IvyS'  # Flag Counter handle, e.g. 's05/AbCd'. Empty = no counter in the footer

def inline(D, W, H, cls='', prefix='', label='', fill=False):
    b = ''.join(D.defs)+'\0'+''.join(D.out)
    if prefix: b = b.replace('id="q', f'id="{prefix}q').replace('url(#q', f'url(#{prefix}q')
    fit = ' preserveAspectRatio="xMidYMid slice"' if fill else ''
    d, o = b.split('\0'); a = f'role="img" aria-label="{label}"' if label else 'aria-hidden="true"'
    return f'<svg class="{cls}" viewBox="0 0 {W} {H}"{fit} {a}><defs>{d}</defs>{o}</svg>'

ME = 'Debora Russo'; AM, GD, NM, VV = 'Domenico Amalfitano', 'Gerardo Di Martino', 'Nicola Mazzocca', 'Valeria Vittorini'
P = [
 (2026, 'Beyond Coverage: Auditable Material-Grounded Urban Knowledge for Network Intelligence', [ME, AM, NM, VV], "AI4DEMONS'26, workshop at CIKM 2026, Rome", '', 'inproceedings', 'booktitle={AI4DEMONS Workshop at CIKM 2026}', 'russo2026beyond', [('Demo', 'https://dera8.github.io/TraceMat/'), ('Code', 'https://github.com/dera8/TraceMat')]),
 (2026, 'A material-aware, multi-modal synthetic dataset for smart city applications: Design and construction', [ME, AM, GD, NM, VV], 'Information Sciences 747, 123461', '10.1016/j.ins.2026.123461', 'article', 'journal={Information Sciences},\n  volume={747},\n  pages={123461}', 'russo2026material', [('Dataset', 'https://doi.org/10.5281/zenodo.18911512')]),
 (2025, 'UR-MAT: A Multimodal, Material-Aware Synthetic Dataset of Urban Scenarios', [ME, NM, VV], 'ACM Multimedia 2025, Dataset Track', '10.1145/3746027.3758314', 'inproceedings', 'booktitle={Proceedings of the 33rd ACM International Conference on Multimedia},\n  pages={13164--13169}', 'russo2025ur', [('Project', 'https://dera8.github.io/UR-MAT/')]),
 (2025, 'Material-Aware Synthetic Data Generation for Smart City Applications', [ME, AM, GD, NM, VV], 'IEEE HPCC / SmartCity / DSS 2025', '10.1109/HPCC67675.2025.00151', 'inproceedings', 'booktitle={2025 IEEE International Conference on High Performance Computing and Communications (HPCC)},\n  pages={1037--1044}', 'russo2025generation', []),
 (2025, 'A Framework for Generating Synthetic Urban Mobility Datasets With Customizable Anomalous Scenarios', [ME, 'Franca Rocco di Torrepadula', 'Luigi Libero Lucio Starace', 'Sergio Di Martino', NM], 'IEEE Open Journal of Intelligent Transportation Systems 6', '10.1109/OJITS.2025.3626948', 'article', 'journal={IEEE Open Journal of Intelligent Transportation Systems},\n  volume={6},\n  pages={1439--1458}', 'russo2025framework', [('Code', 'https://github.com/dera8/SynthCity')]),
 (2023, 'Using SUMO towards Proactive Public Mobility: Some Lessons Learned', ['Franca Rocco di Torrepadula', ME, 'Sergio Di Martino', NM, 'Paolo Sannino'], "SuMob '23, workshop at ACM SIGSPATIAL, Hamburg", '10.1145/3615899.3627932', 'inproceedings', 'booktitle={Proceedings of the 1st ACM SIGSPATIAL International Workshop on Sustainable Mobility},\n  pages={51--58}', 'rocco2023sumo', []),
]
def paper(y, t, au, ve, doi, kind, extra, key, more):
    bib = f'@{kind}{{{key},\n  title={{{t}}},\n  author={{{" and ".join(au)}}},\n  {extra},\n  year={{{y}}}' + (f',\n  doi={{{doi}}}' if doi else '')+'\n}'
    L = ([('Paper', 'https://doi.org/'+doi)] if doi else [])+more
    names = ', '.join(f'<b>{a}</b>' if a == ME else a for a in au)
    return (f'<li><span class="yr">{y}</span><div><h3>{html.escape(t)}</h3><p class="au">{names}</p></div><div><p class="ve">{html.escape(ve)}</p><p class="go">'
            + ''.join(f'<a href="{u}">{n}</a>' for n, u in L)+f'<button type="button" data-bib="{html.escape(bib)}">Copy BibTeX</button></p></div></li>')

# class, ink, dry reflectance at 903.9 nm, where it comes from, relative permittivity at 3.5 GHz.
# Reflectance: TraceMat data/properties/lidar_reflectance_903nm.json (samples: LUMA-SLUM). Permittivity: ITU-R P.2040-4, Table 3.
# A number n = mean of n samples of that class; 'proxy' = samples of a similar material; 'estimate' = no samples.
MATS = [('brick', 'O', .3517, 14, '3.91'), ('glass', 'b', .04, 'estimate', '6.31'), ('steel', '', .2356, 'proxy', 'metal'), ('tiles', 'O', .2304, 12, ''), ('limestone', 'y', .5024, 2, ''), ('plaster', 'y', .65, 'estimate', '2.73'), ('concrete', 'b', .3406, 4, '5.24'),
        ('wood', 'Y', .45, 'estimate', '1.99'), ('cobblestone', 'y', .4015, 'proxy', ''), ('slate', 'B', .1254, 2, ''), ('asphalt', 'b', .174, 9, ''), ('plastic', 'o', .2775, 'proxy', ''), ('gravel', '', .3997, 'proxy', ''), ('unknown', '', None, '', '')]
def tile(i, m, p, rho, src, e):
    v = f'LiDAR {rho*100:.0f}%'+(f', {src}' if isinstance(src, str) else '') if rho else 'no value'
    if e: v += '<br>'+('conductor' if e == 'metal' else f'permittivity {e}')
    return f'<li><button type="button" data-m="{m}" data-rho="{rho or ""}" data-src="{src}" data-e="{e}" aria-pressed="false">{inline(*art.tile(m, p, i+3), prefix="t%d" % i)}<b>{m.capitalize()}</b><span>{v}</span></button></li>'

if __name__ == '__main__':
    urmat.save('../assets/art/urmat.svg')
    t = open('template.html', encoding='utf8').read()
    w = art.word('MATERIALS', ['brick', 'glass', 'tiles', 'cobblestone', 'wood', 'slate', 'limestone', 'steel', 'plastic'], ['O', 'b', 'Y', '', 'o', 'B', 'y', '', 'O'])
    R = dict(screens=city.screens()+''.join(city.scan(m, r) for m, _, r, *_ in MATS if r), city=inline(*city.panorama(), cls='city', label='A doodle street with Bryggen, Canary Wharf, the Louvre, CityLife, Trastevere, Siemensstadt, Eixample and the Maradona stadium, each surface filled with the pattern of its material'),
             trace=inline(*art.tracemat(), prefix='a', label='Doodle: threads tie the walls and roofs around a stadium to a graph of material samples'), synth=inline(*art.synthcity(), prefix='b', fill=True, label='Doodle street map with buses, a tram and one road crossed out'),
             word=inline(*w, prefix='w'), papers=''.join(paper(*p) for p in P), tiles=''.join(tile(i, *m) for i, m in enumerate(MATS)), counter=COUNTER)
    import re
    t = re.sub(r'<!--v-->(.*?)<!--/v-->', r'\1' if COUNTER else '', t, flags=re.S)
    import hashlib  # version the CSS and JS, so a cached copy never meets a newer page
    for f in ('assets/site.css', 'assets/site.js'): t = t.replace(f'"{f}"', f'"{f}?v={hashlib.sha256(open("../"+f, encoding="utf8").read().encode()).hexdigest()[:8]}"')
    for k, v in R.items(): t = t.replace('{{'+k+'}}', v)
    open('../index.html', 'w', encoding='utf8', newline='\n').write(t); print(len(t)//1024, 'KB')
