"""Składa strony z plików w tym katalogu. Uruchom: python3 zrodla/buduj.py (potrzebny ImageMagick)."""
import re, shutil, subprocess, pathlib
Z = pathlib.Path(__file__).parent; W = Z.parent
ADRES = 'https://marcinmoskala.com/wojczal-strona/'
K = 'https://www.krzysztofwojczal.pl/'
LINKI = {'K': K, 'YT': 'https://www.youtube.com/watch?v=', 'KANAL': 'https://www.youtube.com/@KrzysztofWojczal', 'PAT': 'https://patronite.pl/krzysztofwojczal',
 'POTEGA': K+'produkt/polska-do-potegi-potencjal-i-strategia-przedsprzedaz/',
 'A1': K+'nowy-wpis/hegemonia-usa-juz-upadla-analiza/', 'A2': K+'nowy-wpis/nowy-amerykanski-porzadek-projekt-wielkiej-reindustrializacji-usa/',
 'A3': K+'nowy-wpis/do-konca-2026-rosja-podbije-ukraine-albo-usa-ja-rozgromi/', 'A4': K+'nowy-wpis/z-chinami-unia-i-polska-polegna/',
 'A5': K+'nowy-wpis/iii-wojna-swiatowa-czy-porozumienie-usa-i-chin-do-2026-roku-analiza/',
 'P1': K+'geopolityka/europa-wschodnia/rosja-europa-wschodnia/do-2022-roku-rosja-wywola-wojne-w-europie-lub-na-bliskim-wschodzie/',
 'P2': K+'geopolityka/europa-centralna/ukraina/czy-rosja-dokona-inwazji-na-ukraine-i-jak-moze-ona-przebiegac-analiza/'}
STRONY = [
 ('obecna', 'Obecna, dobrze zrobiona', 'Znajomy układ i kolory: czarne belki, niebieskie akcenty, baner z cytatem i książkami. Dla czytelników, którzy mają od razu poznać stronę.', 'Analizy geopolityczne Krzysztofa Wojczala: USA, Chiny, Rosja, Ukraina i bezpieczeństwo Polski.'),
 ('gabinet', 'Gabinet analityka', 'Jak dobre pismo o polityce międzynarodowej. Na wejściu jedna duża analiza z tabelą ocen USA, Chin i Rosji, dalej prognozy z datami.', 'Analizy i prognozy Krzysztofa Wojczala z datami publikacji. Kto ma dziś cechy supermocarstwa?'),
 ('nastepna-dekada', 'Następna Dekada', 'Ta sama oprawa co na YouTube. Najpierw filmy, potem oś prognoz: tych, które już się rozstrzygnęły, i tych, które czekają.', 'Następna Dekada: prognozy strategiczne Krzysztofa Wojczala. Filmy, analizy i książki.'),
 ('kancelaria', 'Kancelaria', 'Spokojna i elegancka, jak strona dobrej kancelarii prawnej. Na wejściu autor, dalej obszary analiz, prognozy, życiorys i książki.', 'Krzysztof Wojczal, prawnik i analityk geopolityczny. Analizy, prognozy i książki.')]
def kolumna(t, l): return f'<div><h2>{t}</h2><ul>' + ''.join(f'<li><a href="{u}">{n}</a></li>' for n, u in l) + '</ul></div>'
STOPKA = kolumna('Czytaj', [('Wszystkie teksty', '{K}'), ('W mediach', '{K}w-mediach/'), ('O autorze', '{K}o-mnie/')]) + kolumna('Obserwuj', [('YouTube', '{KANAL}'), ('X', 'https://x.com/KWojczal'), ('Facebook', 'https://www.facebook.com/profile.php?id=100028877363478'), ('Patronite', '{PAT}')]) + kolumna('Sklep', [('Książki i e-booki', '{K}sklep/'), ('Regulamin sklepu', '{K}regulamin-sklepu/'), ('Polityka prywatności', '{K}polityka-prywatnosci/')])
# Oceny z grafiki autora do analizy „Hegemonia USA już upadła?”: p = ma, h = częściowo, o = nie ma
OCENY = [('Nuklearny', 'pop'), ('Militarny', 'ppp'), ('Polityczny', 'poo'), ('Finansowy', 'poo'), ('Gospodarczy', 'ppo'), ('Technologiczny', 'pho'), ('Przemysłowy', 'pph'), ('Energetyczny', 'pop'), ('Surowce krytyczne', 'opo'), ('Szlaki handlowe', 'poo'), ('Kulturowy', 'poo')]
SLOWA = {'p': 'ma', 'h': 'częściowo', 'o': 'nie ma'}
assert [sum({'p': 1, 'h': .5, 'o': 0}[o[i]] for _, o in OCENY) for i in range(3)] == [10, 4.5, 3.5]
OCENA = ''.join(f'<tr><th scope="row">{n}</th>' + ''.join(f'<td><i class="k {c}"></i><span class="ukryte">{SLOWA[c]}</span></td>' for c in o) + '</tr>' for n, o in OCENY)
def im(*a): return subprocess.run(['magick', *map(str, a)], check=True, capture_output=True, text=True).stdout
ROZ = {}
def obraz(m):
    n, alt, atr, sizes, *teraz = m[1].split('|')
    if n not in ROZ:
        src = Z/'grafiki'/f'{n}.webp'; w, h = map(int, im('identify', '-format', '%w %h', src).split())
        sz = sorted({s for s in (400, 800, 1280, 1600) if s < w*.9} | {w})
        for s in sz:
            cel = W/'img'/f'{n}-{s}.webp'
            if not cel.exists() or cel.stat().st_mtime < src.stat().st_mtime: im(src, '-resize', f'{s}x', '-quality', '80', cel)
        ROZ[n] = (w, h, sz)
    w, h, sz = ROZ[n]
    return (f'<img src="../img/{n}-{sz[-1]}.webp" srcset="' + ', '.join(f'../img/{n}-{s}.webp {s}w' for s in sz) + f'" sizes="{sizes}" width="{w}" height="{h}" alt="{alt}" '
            + ('' if atr == 'a' else atr + ' ') + ('fetchpriority="high"' if teraz else 'loading="lazy" decoding="async"') + '>')
def glowa(tytul, opis, kolor, fonty, sciezka, kat):
    wst = ''.join(f'<link rel="preload" href="{kat}fonty/{f}.woff2" as="font" type="font/woff2" crossorigin>\n' for f in fonty)
    return f'''<!doctype html>
<html lang="pl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{tytul}</title>
<meta name="description" content="{opis}">
<meta name="robots" content="noindex">
<meta name="theme-color" content="{kolor}">
<meta property="og:type" content="website">
<meta property="og:locale" content="pl_PL">
<meta property="og:title" content="{tytul}">
<meta property="og:description" content="{opis}">
<meta property="og:url" content="{ADRES}{sciezka}">
<meta property="og:image" content="{ADRES}img/podglad-{(sciezka or "nastepna-dekada/")[:-1]}.jpg">
<meta property="og:image:width" content="1440">
<meta property="og:image:height" content="900">
<meta property="og:image:alt" content="{tytul}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{kat}img/ikona.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="{kat}img/ikona-180.png">
{wst}<link rel="stylesheet" href="{kat}wspolne/podstawa.css">
'''
(W/'img').mkdir(exist_ok=True)
shutil.copy(Z/'grafiki/scena-telefon.webp', W/'img')
for nr, (q, nazwa, _, opis) in enumerate(STRONY, 1):
    s = (Z/f'{q}.html').read_text()
    kolor = re.search('KOLOR:(#[0-9a-f]{6})', s)[1]; fonty = re.search('FONT:(.*?)-->', s)[1].split(',')
    s = re.sub(r'<!--.*?-->\n?', '', s)
    s = s.replace('{STOPKA}', STOPKA).replace('{OCENA}', OCENA)
    s = re.sub(r'<button (class="btn"[^>]*)>Zapisz się', r'<button \1 disabled>Zapisz się', s)  # włącza go strona.js
    s = re.sub(r'\{IMG (.*?)\}', obraz, s)
    for k, v in LINKI.items(): s = s.replace('{'+k+'}', v)
    css, tresc = re.search(r'(<style>.*?</style>)\n(.*)', s, re.S).groups()
    pasek = '<nav class="wybor" aria-label="Wybór stylu"><a href="../">Style</a>' + ''.join(f'<a href="../{x}/" aria-label="Styl {i}: {t}"{" aria-current=page" if x == q else ""}>{i}</a>' for i, (x, t, *_) in enumerate(STRONY, 1)) + '</nav>'
    (W/q).mkdir(exist_ok=True)
    (W/q/'index.html').write_text(glowa('Krzysztof Wojczal – analizy i prognozy geopolityczne', opis, kolor, fonty, q+'/', '../') + css + '\n<script>document.documentElement.classList.add("js")</script>\n<script src="../wspolne/strona.js" defer></script>\n</head>\n<body>\n<a class="przejdz" href="#tresc">Przejdź do treści</a>\n' + tresc.strip() + '\n' + pasek + '\n</body>\n</html>\n')
for q, *_ in STRONY:
    for s in (720, 1440):
        im(W/f'img/podglad-{q}.jpg', '-resize', f'{s}x', '-quality', '82', W/f'img/podglad-{q}-{s}.webp')
karty = ''.join(f'<li><a href="{q}/"><img src="img/podglad-{q}-720.webp" srcset="img/podglad-{q}-720.webp 720w, img/podglad-{q}-1440.webp 1440w" sizes="(max-width:760px) calc(100vw - 40px), 640px" width="1440" height="900" alt=""><h2>{i}. {t}</h2><p>{d}</p></a></li>\n' for i, (q, t, d, _) in enumerate(STRONY, 1))
(W/'index.html').write_text(glowa('Krzysztof Wojczal: cztery propozycje nowej strony', 'Cztery style strony głównej do wyboru.', '#e4e7e9', ['schibsted-grotesk-400-700-latin', 'schibsted-grotesk-400-700-latin-ext'], '', '') + '''<style>
:root{--fokus:#1c1f22}body{font:18px/1.55 'Schibsted Grotesk',Arial,sans-serif;color:#1c1f22;background:#e4e7e9}
main{max-width:1384px;margin:0 auto;padding:72px 32px 96px}h1{font-size:clamp(36px,4.6vw,62px);line-height:1.05;letter-spacing:-.025em;margin-bottom:18px}
main>p{margin-bottom:56px;max-width:38em}ul{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:60px 44px}
a{color:inherit;text-decoration:none;display:block}img{width:100%;border:1px solid #b4babe}h2{font-size:27px;line-height:1.2;letter-spacing:-.015em;margin:20px 0 6px}li p{max-width:34em}a:hover h2{text-decoration:underline;text-underline-offset:.15em}
@media(max-width:760px){main{padding:44px 20px 64px}ul{grid-template-columns:minmax(0,1fr);gap:44px}main>p{margin-bottom:36px}}
</style>
</head>
<body>
<main>
<h1>Cztery propozycje nowej strony</h1>
<p>Każda to pełna strona główna z prawdziwymi tekstami, filmami i książkami. Różnią się stylem i tym, co widać najpierw. Warto je obejrzeć także na telefonie.</p>
<ul>
''' + karty + '</ul>\n</main>\n</body>\n</html>\n')
print('gotowe')
