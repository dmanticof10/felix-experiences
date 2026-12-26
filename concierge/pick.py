"""Private photo-choice page for Daniel (preview only, delete before merging). Run after build.py: python3 pick.py site"""
import os, sys, json
G = [
 ("A", "Buenos Aires", "City tour, home page and plans. All taken in Buenos Aires.", [(27396176,"Recoleta-style courtyard"),(33126408,"Teatro Colón, inside"),(33126369,"Teatro Colón, chandeliers"),(13132908,"Teatro Colón, evening"),(34995912,"Marble hallway"),(22718715,"Libertad Palace at night"),(20897606,"Alvear Tower at sunset"),(33965937,"Historic building")]),
 ("B", "Asado and steak", "Argentine asado and the food section.", [(24205183,"Chef with Argentine steak"),(16041746,"Steaks over fire"),(36917740,"Wood-fired oven"),(1639563,"Beef fillet, plated"),(31235409,"Sliced steak, warm light"),(36169162,"Chef finishing a plate"),(34434637,"Restaurant steak table")]),
 ("C", "Wine", "Wine tasting.", [(5490196,"Pouring in the winery"),(34981128,"Sommelier"),(29441413,"Red wine being poured"),(2440528,"Glass on a barrel"),(11851422,"Cellar shelves"),(34592276,"Bottle and glass")]),
 ("D", "Estancia and horses", "Estancia day. All taken in Argentina.", [(31705744,"Mansion in Lobos"),(31679152,"Castle in Lobos"),(39726829,"Salon opening to the garden"),(29347661,"Polo in Buenos Aires"),(29347650,"Polo match"),(34144376,"Horse-drawn carriage"),(34144368,"Gaucho riding (on the site now)")]),
 ("E", "Boats", "Tigre and the Delta. E1 to E5 were not taken in Tigre; E6 and E7 are the real Delta photos on the site now.", [(29859220,"Polished wooden boat"),(32800977,"Wooden speedboat from above"),(29422003,"Vintage boat at sunset"),(36539509,"Classic wooden motorboat"),(20927246,"Steering wheel detail"),(41001268,"Delta, on the site now"),(36699748,"Delta canal, on the site now")]),
 ("F", "Driver and airport", "Transfers.", [(36377043,"Chauffeur loading luggage"),(36498953,"Chauffeur beside the car"),(36377058,"Chauffeur and black SUV"),(15774577,"Opening the door"),(8425380,"Stepping into the car"),(17455628,"Limousine interior")]),
 ("G", "Restaurants", "Restaurant page and cards.", [(6839642,"Candlelit fine dining"),(941861,"Elegant room, wine glasses"),(36747296,"Quiet table, candle"),(40148420,"Candlelit setting"),(32738699,"Warm dining room"),(17580243,"Glasses and candles")]),
 ("H", "Evenings", "Nightlife page.", [(36189461,"Cocktail, close up"),(36366519,"Three cocktails, green velvet"),(38935454,"Cocktails on marble"),(15879552,"Art deco bar"),(15750727,"Bartender pouring"),(36189464,"Martini")]),
 ("I", "Mate", "Empanadas and mate.", [(13011098,"Mate and alfajores"),(787674,"Mate on wood"),(13246793,"Leather mate"),(6891487,"Copper mate"),(25436250,"Mate and bombilla"),(8279918,"On the site now")]),
]
u = lambda i, w, h: f"https://images.pexels.com/photos/{i}/pexels-photo-{i}.jpeg?auto=compress&cs=tinysrgb&fit=crop&w={w}&h={h}"
sec = ""
for k, t, p, items in G:
    cells = "".join(f'<label><input type="checkbox" value="{k}{n}"><img src="{u(i,560,420)}" alt="" width="560" height="420"><span><b>{k}{n}</b> {c}</span></label>' for n, (i, c) in enumerate(items, 1))
    sec += f"<section><h2>{k}. {t}</h2><p>{p}</p><div class=g>{cells}</div></section>"
html = f"""<!DOCTYPE html><html lang=en><head><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><meta name=robots content=noindex><title>Choose your photos</title><style>
body{{margin:0 auto;max-width:1200px;padding:24px 20px 120px;font:16px/1.5 system-ui,sans-serif;color:#1b2320}}h1,h2{{font-family:Georgia,serif;font-weight:400;margin:0}}section{{margin-top:36px}}p{{margin:4px 0 14px;color:#59635f}}
.g{{display:grid;grid-template-columns:repeat(4,1fr);gap:14px}}@media(max-width:800px){{.g{{grid-template-columns:1fr 1fr}}}}label{{cursor:pointer;position:relative;display:block}}img{{width:100%;height:auto;display:block;background:#e6ebe7;outline:4px solid transparent}}input{{position:absolute;top:10px;left:10px;width:26px;height:26px;accent-color:#1f3a30}}label:has(:checked) img{{outline-color:#1f3a30}}span{{display:block;font-size:.88rem;margin-top:7px}}
.bar{{position:fixed;left:0;right:0;bottom:0;background:#16261f;color:#fff;padding:14px 20px;display:flex;gap:16px;align-items:center;justify-content:space-between}}button{{font:500 1rem system-ui;padding:12px 20px;border:0;background:#fff;color:#1f3a30;cursor:pointer;flex:none}}</style></head><body>
<h1>Choose your photos</h1><p>Tick two or three in each group. Then press Copy and paste your list in our chat.</p>{sec}
<div class=bar><span id=o>Nothing chosen yet</span><button id=b>Copy</button></div>
<script>const q=()=>[...document.querySelectorAll(':checked')].map(i=>i.value).join(', '),o=document.getElementById('o'),b=document.getElementById('b');document.onchange=()=>{{o.textContent=q()||'Nothing chosen yet';b.textContent='Copy'}};b.onclick=()=>{{const t='My photos: '+q();(navigator.clipboard?navigator.clipboard.writeText(t):Promise.reject()).then(()=>b.textContent='Copied',()=>prompt('Copy this:',t))}}</script></body></html>"""
d = os.path.join(sys.argv[1], "pick"); os.makedirs(d, exist_ok=True); open(os.path.join(d, "index.html"), "w", encoding="utf-8").write(html)
