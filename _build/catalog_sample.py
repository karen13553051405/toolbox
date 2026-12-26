# Ten made-up products for the /catalog-rewrite sample. Checked at build time by check().
# Fields: sku, brand, before, amazon, hl, ebay, etsy, shopify, de, de_hl, fr, fr_hl, es, es_hl, flags
S = [
dict(sku="OAK-COL-BRN-M", brand="Oakpaw",
 before="Personalized Leather Dog Collar with Engraved Brass Name Plate, Handmade Gift for Dog Lovers, Brown",
 amazon="Oakpaw Personalized Leather Dog Collar, Brown, Medium",
 hl="Engraved brass name plate, full-grain leather, handmade, gift for dog lovers",
 ebay="Oakpaw Personalized Leather Dog Collar Engraved Brass Name Plate Brown Medium",
 etsy="Personalized Leather Dog Collar with Engraved Brass Name Plate, Brown, Medium",
 shopify="Personalized Leather Dog Collar, Engraved Name Plate",
 de="Oakpaw Personalisiertes Lederhalsband für Hunde, Braun, Größe M",
 de_hl="Gravierte Namensplakette aus Messing, Vollnarbenleder, handgefertigt, Geschenk für Hundefreunde",
 fr="Oakpaw Collier pour chien en cuir personnalisé, marron, taille M",
 fr_hl="Plaque nominative en laiton gravée, cuir pleine fleur, fait main, cadeau pour les amoureux des chiens",
 es="Oakpaw Collar de cuero personalizado para perro, marrón, talla M",
 es_hl="Placa con nombre de latón grabada, cuero de plena flor, hecho a mano, regalo para amantes de los perros",
 flags="Medium: add the neck size range in cm and inches, it isn't in your data."),
dict(sku="BN-BTL-32-SAG", brand="Brightnest",
 before="BRIGHTNEST Stainless Steel Insulated Water Bottle 32 oz Vacuum Double Wall Leak Proof BPA Free Keeps Drinks Cold 24 Hours Hot 12 Hours for Gym Sports Travel, Sage Green",
 amazon="Brightnest Insulated Water Bottle, 32 oz, Stainless Steel, Sage Green",
 hl="Double-wall vacuum insulation, keeps drinks cold 24 hours and hot 12 hours, leak-proof lid, BPA-free",
 ebay="Brightnest Insulated Stainless Steel Water Bottle 32 oz Leak Proof Sage Green",
 etsy="",
 shopify="Insulated Water Bottle, 32 oz, Sage Green",
 de="Brightnest Isolierte Trinkflasche aus Edelstahl, 950 ml, Salbeigrün",
 de_hl="Doppelwandig vakuumisoliert, hält Getränke 24 Std. kalt und 12 Std. heiß, auslaufsicherer Deckel, BPA-frei",
 fr="Brightnest Gourde isotherme en acier inoxydable, 950 ml, vert sauge",
 fr_hl="Double paroi isolée sous vide, garde au froid 24 h et au chaud 12 h, bouchon étanche, sans BPA",
 es="Brightnest Botella térmica de acero inoxidable, 950 ml, verde salvia",
 es_hl="Doble pared con aislamiento al vacío, mantiene frío 24 h y calor 12 h, tapa antigoteo, sin BPA",
 flags="Cold 24 h and hot 12 h are claims: keep them only if your own tests back them up. 32 oz shown as 950 ml for Europe: check your label. Etsy left empty: resold factory-made goods don't meet Etsy's Creativity Standards."),
dict(sku="CASE-16PM-CLR", brand="",
 before="Phone Case Compatible with iPhone 16 Pro Max Clear Shockproof Slim Cover Anti-Yellowing Military Grade Drop Protection",
 amazon="Clear Case for iPhone 16 Pro Max, Shockproof Slim Cover, Anti-Yellowing",
 hl="Drop protection, slim fit, clear back that resists yellowing",
 ebay="Clear Shockproof Case for iPhone 16 Pro Max Slim Anti-Yellowing Cover",
 etsy="",
 shopify="Clear Shockproof Case for iPhone 16 Pro Max",
 de="Transparente Hülle für iPhone 16 Pro Max, stoßfest, dünn, vergilbungsfrei",
 de_hl="Schutz bei Stürzen, schlanke Passform, klare Rückseite, die nicht vergilbt",
 fr="Coque transparente pour iPhone 16 Pro Max, antichoc, anti-jaunissement",
 fr_hl="Protection contre les chutes, coupe fine, dos transparent qui ne jaunit pas",
 es="Funda transparente para iPhone 16 Pro Max, antigolpes, antiamarilleo",
 es_hl="Protección contra caídas, ajuste delgado, parte trasera transparente que no amarillea",
 flags="No brand in your data: Amazon expects your brand first, so add it to every title. 'Military Grade' removed: put it back only if you have drop-test results. Etsy left empty: resold factory-made goods don't meet Etsy's Creativity Standards."),
dict(sku="KH-MUG-12-SPK", brand="Kilnhouse",
 before="Handmade Ceramic Coffee Mug 12 oz Speckled Stoneware Pottery Mug Unique Gift for Her Mom Birthday Christmas",
 amazon="Kilnhouse Handmade Ceramic Coffee Mug, Speckled Stoneware, 12 oz",
 hl="Handmade stoneware pottery mug, speckled glaze, a gift for birthdays or Christmas",
 ebay="Kilnhouse Handmade Ceramic Coffee Mug 12 oz Speckled Stoneware Pottery Gift",
 etsy="Handmade Speckled Ceramic Coffee Mug, 12 oz Stoneware Pottery",
 shopify="Speckled Stoneware Coffee Mug, 12 oz",
 de="Kilnhouse Handgemachte Keramik-Kaffeetasse, gesprenkeltes Steinzeug, 350 ml",
 de_hl="Handgefertigte Tasse aus Steinzeug, gesprenkelte Glasur, Geschenk zum Geburtstag oder zu Weihnachten",
 fr="Kilnhouse Mug à café en céramique fait main, grès moucheté, 350 ml",
 fr_hl="Mug en grès fait main, émail moucheté, idée cadeau d'anniversaire ou de Noël",
 es="Kilnhouse Taza de café de cerámica hecha a mano, gres moteado, 350 ml",
 es_hl="Taza de gres hecha a mano, esmalte moteado, regalo de cumpleaños o Navidad",
 flags="Gift and occasion words moved out of the titles into highlights (put them in Etsy tags). Microwave and dishwasher safe? Buyers look for it, but it isn't in your data. 12 oz shown as 350 ml: check."),
dict(sku="RL-SOCK-MER-L3", brand="Ridgeline",
 before="Men's Merino Wool Hiking Socks Cushioned Crew Socks Moisture Wicking Anti Odor Thermal Winter Boot Socks 3 Pairs Size L",
 amazon="Ridgeline Men's Merino Wool Hiking Socks, Cushioned Crew, 3 Pairs, Large",
 hl="Moisture-wicking, odor-resistant, thermal for winter boots",
 ebay="Ridgeline Mens Merino Wool Hiking Socks Cushioned Crew Thermal 3 Pairs Size L",
 etsy="",
 shopify="Men's Merino Hiking Socks, Cushioned Crew, 3 Pairs",
 de="Ridgeline Merino Wandersocken für Herren, gepolstert, 3 Paar, Größe L",
 de_hl="Feuchtigkeitsableitend, geruchshemmend, wärmend für Winterstiefel",
 fr="Ridgeline Chaussettes de randonnée homme en mérinos, 3 paires, taille L",
 fr_hl="Évacuent l'humidité, anti-odeurs, chaudes pour les bottes d'hiver",
 es="Ridgeline Calcetines de senderismo de merino para hombre, 3 pares, talla L",
 es_hl="Absorben la humedad, antiolor, térmicos para botas de invierno",
 flags="Wool percentage missing from your data: add it to the highlights. Size L: add the shoe sizes it fits, with EU sizes for the German, French and Spanish rows. Etsy left empty: resold factory-made goods don't meet Etsy's Creativity Standards."),
dict(sku="LF-RAINBOW-7", brand="Little Fern",
 before="Wooden Stacking Rainbow Toy 7 Pieces Montessori Toys for 1 2 3 Year Old Toddlers Educational Learning Baby Gift",
 amazon="Little Fern Wooden Rainbow Stacking Toy, 7 Pieces, for Toddlers 1-3 Years",
 hl="Montessori-style educational toy, a gift for babies and toddlers",
 ebay="Little Fern Wooden Rainbow Stacking Toy 7 Pieces Montessori Toddler 1-3 Years",
 etsy="Wooden Rainbow Stacking Toy, 7 Piece Montessori Toy for Toddlers",
 shopify="Wooden Rainbow Stacker, 7 Pieces",
 de="Little Fern Stapel-Regenbogen aus Holz, 7 Teile, für 1- bis 3-Jährige",
 de_hl="Lernspielzeug im Montessori-Stil, Geschenk für Babys und Kleinkinder",
 fr="Little Fern Arc-en-ciel en bois à empiler, 7 pièces, enfants de 1 à 3 ans",
 fr_hl="Jouet éducatif d'inspiration Montessori, idée cadeau pour bébés et tout-petits",
 es="Little Fern Arcoíris de madera apilable, 7 piezas, para niños de 1 a 3 años",
 es_hl="Juguete educativo de estilo Montessori, regalo para bebés y niños pequeños",
 flags="The age range is a safety claim: use the one on your test report and packaging. Etsy title given, but list it there only if you make or design it yourself."),
dict(sku="SM-ROSEHIP-30", brand="Sunmoss",
 before="Organic Rosehip Seed Oil 100% Pure Cold Pressed for Face Skin Hair Nails Anti Aging Moisturizer 1 fl oz",
 amazon="Sunmoss Organic Rosehip Seed Oil, Cold-Pressed, Face and Hair Oil, 1 fl oz",
 hl="Pure cold-pressed oil for face, skin, hair and nails, daily moisturizer",
 ebay="Sunmoss Organic Rosehip Seed Oil Cold Pressed 1 fl oz Face Skin Hair Nails",
 etsy="",
 shopify="Organic Rosehip Seed Oil, 1 fl oz",
 de="Sunmoss Bio-Hagebuttenkernöl, kaltgepresst, für Gesicht und Haare, 30 ml",
 de_hl="Reines kaltgepresstes Öl für Gesicht, Haut, Haare und Nägel, tägliche Feuchtigkeitspflege",
 fr="Sunmoss Huile de rose musquée bio, pressée à froid, visage, cheveux, 30 ml",
 fr_hl="Huile pure pressée à froid pour le visage, la peau, les cheveux et les ongles, hydratation quotidienne",
 es="Sunmoss Aceite de rosa mosqueta ecológico, prensado en frío, 30 ml",
 es_hl="Aceite puro prensado en frío para rostro, piel, cabello y uñas, hidratación diaria",
 flags="'Organic' (Bio, bio, ecológico) needs a certificate for each market: keep it only if you have one. 'Anti Aging' removed: a claim to keep only if you can back it up. 1 fl oz shown as 30 ml: check your label. Etsy left empty: resold factory-made goods don't meet Etsy's Creativity Standards."),
dict(sku="LC-SHOP-4FT-4PK", brand="Lumacraft",
 before="LED Shop Light 4FT 5000K Daylight 40W Linkable Ceiling Light Fixture for Garage Workshop Basement 4400 Lumens 4 Pack",
 amazon="Lumacraft 4 ft LED Shop Light, 40W, 5000K Daylight, 4400 Lumens, 4 Pack",
 hl="Linkable ceiling light fixture for garage, workshop and basement",
 ebay="Lumacraft 4 ft LED Shop Light 40W 5000K 4400 Lumens Linkable Garage 4 Pack",
 etsy="",
 shopify="4 ft Linkable LED Shop Light, 40W, 5000K, 4 Pack",
 de="Lumacraft LED-Werkstattleuchte, 120 cm, 40 W, 5000 K Tageslicht, 4er-Pack",
 de_hl="Verbindbare Deckenleuchte für Garage, Werkstatt und Keller, 4400 Lumen",
 fr="Lumacraft Réglette LED d'atelier 120 cm, 40 W, 5000 K, lot de 4",
 fr_hl="Plafonnier raccordable, lumière du jour, pour garage, atelier et sous-sol, 4400 lumens",
 es="Lumacraft Lámpara LED de taller 120 cm, 40 W, 5000 K luz día, pack de 4",
 es_hl="Plafón enlazable para garaje, taller y sótano, 4400 lúmenes",
 flags="4 ft shown as 120 cm: check the real length. Before using the German, French and Spanish rows, confirm you have a European version (voltage and plug). Etsy left empty: resold factory-made goods don't meet Etsy's Creativity Standards."),
dict(sku="ML-INIT-GF14", brand="Mira Lane",
 before="Dainty Gold Initial Necklace 14K Gold Filled Personalized Letter Pendant Minimalist Jewelry Bridesmaid Gift for Women",
 amazon="Mira Lane 14K Gold Filled Initial Necklace, Personalized Letter Pendant",
 hl="Dainty minimalist jewelry for women, a bridesmaid gift",
 ebay="Mira Lane 14K Gold Filled Initial Necklace Personalized Letter Pendant Dainty",
 etsy="Dainty Initial Necklace, 14K Gold Filled Personalized Letter Pendant",
 shopify="Gold Filled Initial Necklace",
 de="Mira Lane Buchstabenkette, 14K Gold-Filled, personalisierter Anhänger",
 de_hl="Zierlicher, minimalistischer Schmuck für Damen, Geschenk für Brautjungfern",
 fr="Mira Lane Collier initiale gold filled 14K, pendentif lettre personnalisé",
 fr_hl="Bijou fin et minimaliste pour femme, cadeau pour demoiselle d'honneur",
 es="Mira Lane Collar inicial gold filled 14K, colgante de letra personalizado",
 es_hl="Joya delicada y minimalista para mujer, regalo para damas de honor",
 flags="'Gold filled' is a material term, not solid gold: keep it exactly as your supplier states it. In German, French and Spanish we kept the English term instead of a local one such as 'plaqué or', which can mean something else."),
dict(sku="SP-MAT-6-PUR", brand="Stillpoint",
 before="BEST Yoga Mat!!! Non Slip Yoga Mat Thick 1/4 Inch Exercise Mat Yoga Mat for Women Men Home Gym Pilates Mat with Carrying Strap ~ Purple",
 amazon="Stillpoint Non-Slip Yoga Mat, 1/4 Inch Thick, with Carrying Strap, Purple",
 hl="Exercise mat for home gym, yoga and Pilates, for women and men",
 ebay="Stillpoint Non Slip Yoga Mat 1/4 Inch Thick Exercise Pilates Mat Strap Purple",
 etsy="",
 shopify="Non-Slip Yoga Mat, 1/4 Inch, Purple",
 de="Stillpoint Rutschfeste Yogamatte, 6 mm dick, mit Tragegurt, Lila",
 de_hl="Trainingsmatte für Yoga, Pilates und Fitness zu Hause, für Damen und Herren",
 fr="Stillpoint Tapis de yoga antidérapant épais 6 mm avec sangle, violet",
 fr_hl="Tapis d'exercice pour le yoga, le Pilates et le sport à la maison, femme et homme",
 es="Stillpoint Esterilla de yoga antideslizante, 6 mm, con correa, morado",
 es_hl="Esterilla de ejercicio para yoga, pilates y gimnasio en casa, para mujer y hombre",
 flags="Removed 'BEST', '!!!' and '~': Amazon rejects ! and ~ in titles, and words like 'best' don't belong there. 1/4 inch shown as 6 mm: check the real thickness. Etsy left empty: resold factory-made goods don't meet Etsy's Creativity Standards."),
]

BANNED = set("~!*$?_{}#<>|;^")
SMALL = {"a","an","and","or","for","with","of","the","to","in","de","en","la","le","y","et","pour","para","con","für","und","du","des","aus","à","da"}

def _count_words(t):
    import re
    from collections import Counter
    return Counter(w for w in re.findall(r"[^\W\d_][\w'-]*", t.lower()) if w not in SMALL)

def check():
    errs = []
    for r in S:
        lim = {"amazon":75,"de":75,"fr":75,"es":75,"hl":125,"de_hl":125,"fr_hl":125,"es_hl":125,"ebay":80,"etsy":140}
        for k, n in lim.items():
            if len(r[k]) > n: errs.append(f"{r['sku']} {k} {len(r[k])}>{n}")
        for k in ("amazon","de","fr","es","hl","de_hl","fr_hl","es_hl"):
            if BANNED & set(r[k]): errs.append(f"{r['sku']} {k} banned char")
            for w, c in _count_words(r[k]).items():
                if c > 2: errs.append(f"{r['sku']} {k} '{w}' x{c}")
        if r["brand"] and not all(r[k].startswith(r["brand"]) for k in ("amazon","de","fr","es","ebay")):
            errs.append(f"{r['sku']} brand not first")
        if r["etsy"] and len(r["etsy"].split()) >= 15: errs.append(f"{r['sku']} etsy words")
    if errs: raise SystemExit("catalog sample: " + "; ".join(errs))

COLS = [("sku","SKU"),("before","Before"),("amazon","Amazon title"),("hl","Item Highlights"),("ebay","eBay title"),("etsy","Etsy title"),("shopify","Shopify title"),("de","Amazon.de title"),("de_hl","Amazon.de highlights"),("fr","Amazon.fr title"),("fr_hl","Amazon.fr highlights"),("es","Amazon.es title"),("es_hl","Amazon.es highlights"),("flags","Check before upload")]

def csv_text():
    import csv, io
    b = io.StringIO()
    w = csv.writer(b)
    w.writerow([h for _, h in COLS])
    for r in S: w.writerow([r[k] for k, _ in COLS])
    return "\ufeff" + b.getvalue()

if __name__ == "__main__":
    check()
    for r in S:
        print(r["sku"], *[f"{k}={len(r[k])}" for k in ("before","amazon","hl","ebay","etsy","de","fr","es","de_hl","fr_hl","es_hl")])
