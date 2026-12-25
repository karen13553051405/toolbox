# Builds the ShopPhoto Kit browser extension: dist/edge.zip and dist/firefox.zip
import re,json,os,shutil,zipfile
from PIL import Image
V="1.0.0"
L=["en","de","fr","es","zh_CN"]
S={
"name":["ShopPhoto Kit: Listing Photo Resizer, Titles & Fees","ShopPhoto Kit: Produktfotos, Titel & Gebühren","ShopPhoto Kit : photos produit, titres et frais","ShopPhoto Kit: fotos de producto, títulos y tarifas","ShopPhoto Kit：商品图尺寸、标题和费用"],
"desc":["Resize product photos for Etsy, Amazon, Shopify and eBay in one go, check title length and tags, and estimate Etsy fees.","Produktfotos für Etsy, Amazon, Shopify und eBay auf einmal anpassen, Titel und Tags prüfen, Etsy-Gebühren schätzen.","Redimensionnez vos photos pour Etsy, Amazon, Shopify et eBay, vérifiez titres et tags, estimez les frais Etsy.","Ajusta fotos para Etsy, Amazon, Shopify y eBay a la vez, revisa títulos y etiquetas y calcula las tarifas de Etsy.","一次生成 Etsy、Amazon、Shopify、eBay 尺寸的商品图，检查标题长度和标签，估算 Etsy 费用。"],
"open":["Resize photos","Fotos anpassen","Redimensionner des photos","Ajustar fotos","批量改图片尺寸"],
"title":["Listing title","Angebotstitel","Titre de l'annonce","Título del anuncio","商品标题"],
"titlePh":["Paste or type your title","Titel einfügen oder eingeben","Collez ou saisissez votre titre","Pega o escribe tu título","粘贴或输入标题"],
"left":["$1 left","noch $1","$1 restants","quedan $1","还剩 $1"],
"over":["$1 over","$1 zu viel","$1 en trop","sobran $1","超出 $1"],
"hidden":["$1 hidden character(s) found. They count toward the limit.","$1 unsichtbare(s) Zeichen gefunden. Sie zählen zum Limit.","$1 caractère(s) invisible(s) trouvé(s). Ils comptent dans la limite.","$1 carácter(es) invisible(s). Cuentan para el límite.","发现 $1 个看不见的字符，它们也占字数。"],
"clean":["Remove them","Entfernen","Les supprimer","Quitarlos","删除"],
"tags":["Etsy tags, separated by commas","Etsy-Tags, durch Kommas getrennt","Tags Etsy, séparés par des virgules","Etiquetas de Etsy, separadas por comas","Etsy 标签，用逗号分隔"],
"tagsOk":["$1 of 13 tags. All fit.","$1 von 13 Tags. Alle passen.","$1 tags sur 13. Tous conviennent.","$1 de 13 etiquetas. Todas caben.","$1/13 个标签，全部合格。"],
"tagsMany":["$1 tags. Etsy allows 13.","$1 Tags. Etsy erlaubt 13.","$1 tags. Etsy en autorise 13.","$1 etiquetas. Etsy permite 13.","$1 个标签，Etsy 最多 13 个。"],
"tagsLong":["Over 20 characters: $1","Mehr als 20 Zeichen: $1","Plus de 20 caractères : $1","Más de 20 caracteres: $1","超过 20 个字符：$1"],
"tagsDup":["Repeated: $1","Doppelt: $1","En double : $1","Repetidas: $1","重复：$1"],
"fee":["Etsy fees, US shop","Etsy-Gebühren, US-Shop","Frais Etsy, boutique aux États-Unis","Tarifas de Etsy, tienda en EE. UU.","Etsy 费用（美国店铺）"],
"price":["Price $","Preis $","Prix $","Precio $","售价 $"],
"ship":["Shipping charged $","Versand (berechnet) $","Livraison facturée $","Envío cobrado $","向买家收的运费 $"],
"cost":["Your costs $","Deine Kosten $","Vos coûts $","Tus costes $","你的成本 $"],
"feeOut":["Fees $1. You keep $2.","Gebühren $1. Dir bleiben $2.","Frais : $1. Il vous reste $2.","Tarifas: $1. Te quedan $2.","费用 $1，到手 $2。"],
"feeNote":["Listing $0.20, transaction 6.5%, payment 3% + $0.25. Offsite Ads and sales tax not included.","Einstellgebühr $0.20, Transaktion 6,5 %, Zahlung 3 % + $0.25. Ohne Offsite Ads und Sales Tax.","Mise en vente $0.20, transaction 6,5 %, paiement 3 % + $0.25. Hors Offsite Ads et taxe de vente.","Publicación $0.20, transacción 6,5 %, pago 3 % + $0.25. Sin Offsite Ads ni impuestos de venta.","上架费 $0.20、交易费 6.5%、支付处理费 3% + $0.25。不含站外广告和销售税。"],
"h1":["Resize one batch for every marketplace","Ein Stapel Fotos für alle Marktplätze","Un seul lot pour toutes les places de marché","Un lote de fotos para todos los marketplaces","一批照片，各平台尺寸一次生成"],
"lead":["Photos are processed on your device and never uploaded.","Die Fotos werden auf deinem Gerät verarbeitet und nie hochgeladen.","Les photos sont traitées sur votre appareil et jamais envoyées.","Las fotos se procesan en tu equipo y nunca se suben.","图片在你的电脑上处理，不会上传。"],
"drop":["Drop product photos here or click to choose (JPG, PNG, WebP)","Produktfotos hier ablegen oder klicken (JPG, PNG, WebP)","Déposez vos photos ici ou cliquez (JPG, PNG, WebP)","Suelta las fotos aquí o haz clic (JPG, PNG, WebP)","把商品图拖到这里，或点击选择（JPG、PNG、WebP）"],
"etsy":["2000×2000, under 1 MB","2000×2000, unter 1 MB","2000×2000, moins de 1 Mo","2000×2000, menos de 1 MB","2000×2000，小于 1 MB"],
"amazon":["2000×2000, white edges","2000×2000, weiße Ränder","2000×2000, bords blancs","2000×2000, bordes blancos","2000×2000，白边"],
"shopify":["2048×2048","2048×2048","2048×2048","2048×2048","2048×2048"],
"ebay":["1600 px long side, no added edges","1600 px lange Seite, ohne Ränder","1600 px côté long, sans bords","1600 px lado largo, sin bordes","长边 1600，不加边"],
"instagram":["1080×1350 portrait","1080×1350 Hochformat","1080×1350 portrait","1080×1350 vertical","1080×1350 竖版"],
"mode":["Photos that aren't square","Nicht quadratische Fotos","Photos non carrées","Fotos que no son cuadradas","不是正方形的照片"],
"pad":["Keep the whole photo, fill the edges","Ganzes Foto behalten, Ränder füllen","Garder toute la photo, remplir les bords","Mantener la foto entera y rellenar bordes","保留整张图，补边"],
"cover":["Fill the frame, crop the edges","Rahmen füllen, Ränder abschneiden","Remplir le cadre, rogner les bords","Llenar el marco y recortar bordes","铺满画面，裁边"],
"base":["Product name for the files (optional)","Produktname für die Dateien (optional)","Nom du produit pour les fichiers (facultatif)","Nombre del producto para los archivos (opcional)","文件名用的商品名（可不填）"],
"run":["Make all sets","Alle Größen erstellen","Créer tous les formats","Crear todos los tamaños","全部生成"],
"selected":["$1 photo(s) selected.","$1 Foto(s) ausgewählt.","$1 photo(s) sélectionnée(s).","$1 foto(s) seleccionada(s).","已选 $1 张。"],
"limit":["The extension handles 10 photos per batch, so the first 10 will be used. For larger batches and one ZIP, use Pro on shopphotokit.net.","Die Erweiterung verarbeitet 10 Fotos pro Stapel, also die ersten 10. Größere Stapel und eine ZIP-Datei gibt es mit Pro auf shopphotokit.net.","L'extension traite 10 photos par lot : les 10 premières seront utilisées. Pour de plus gros lots et un ZIP, utilisez Pro sur shopphotokit.net.","La extensión procesa 10 fotos por lote, así que se usarán las 10 primeras. Para lotes mayores y un ZIP, usa Pro en shopphotokit.net.","插件每批处理 10 张，会使用前 10 张。更多张数和 ZIP 打包请用 shopphotokit.net 的 Pro。"],
"heic":["HEIC photos aren't supported here. Convert them free on shopphotokit.net first.","HEIC-Fotos werden hier nicht unterstützt. Wandle sie zuerst kostenlos auf shopphotokit.net um.","Les photos HEIC ne sont pas prises en charge ici. Convertissez-les d'abord gratuitement sur shopphotokit.net.","Aquí no se admiten fotos HEIC. Conviértelas antes gratis en shopphotokit.net.","这里不支持 HEIC，请先在 shopphotokit.net 免费转成 JPG。"],
"working":["Working on photo $1 of $2…","Foto $1 von $2 wird bearbeitet…","Photo $1 sur $2 en cours…","Procesando foto $1 de $2…","正在处理第 $1 张，共 $2 张…"],
"done":["Done: $1 files. Click a name to download.","Fertig: $1 Dateien. Zum Herunterladen anklicken.","Terminé : $1 fichiers. Cliquez sur un nom pour télécharger.","Listo: $1 archivos. Haz clic en un nombre para descargar.","完成，共 $1 个文件。点平台名下载。"],
"skipped":["Could not open: $1","Nicht lesbar: $1","Impossible d'ouvrir : $1","No se pudo abrir: $1","打不开：$1"],
"soft":["Enlarged, so check sharpness: $1","Vergrößert, bitte Schärfe prüfen: $1","Agrandies, vérifiez la netteté : $1","Ampliadas, revisa la nitidez: $1","图片被放大，请检查清晰度：$1"],
"more":["More free tools at shopphotokit.net","Mehr kostenlose Tools auf shopphotokit.net","Plus d'outils gratuits sur shopphotokit.net","Más herramientas gratis en shopphotokit.net","更多免费工具：shopphotokit.net"],
"indep":["Independent tool. Not affiliated with Etsy, Amazon, Shopify, eBay or Instagram.","Unabhängiges Tool, nicht mit Etsy, Amazon, Shopify, eBay oder Instagram verbunden.","Outil indépendant, non affilié à Etsy, Amazon, Shopify, eBay ou Instagram.","Herramienta independiente, sin relación con Etsy, Amazon, Shopify, eBay ni Instagram.","独立工具，与 Etsy、Amazon、Shopify、eBay、Instagram 没有关联。"],
}
def msg(t):
    ph={}
    def f(m):
        n=m.group(1)
        if not n: return "$$"
        ph["p"+n]={"content":"$"+n}; return "$P"+n+"$"
    d={"message":re.sub(r"\$([12](?!\d))?",f,t)}
    if ph:d["placeholders"]=ph
    return d
def man(ff):
    m={"manifest_version":3,"name":"__MSG_name__","short_name":"ShopPhoto Kit","description":"__MSG_desc__","version":V,"default_locale":"en",
       "icons":{str(s):f"icon-{s}.png" for s in(16,32,48,128)},"action":{"default_popup":"popup.html","default_title":"ShopPhoto Kit","default_icon":{"16":"icon-16.png","32":"icon-32.png"}},"homepage_url":"https://shopphotokit.net/"}
    if ff:m["browser_specific_settings"]={"gecko":{"id":"extension@shopphotokit.net","strict_min_version":"142.0","data_collection_permissions":{"required":["none"]}}}
    return m
for k,v in S.items(): assert len(v)==5,k
for i in range(5):
    assert len(S["name"][i])<=75 and len(S["desc"][i])<=132,(L[i],len(S["name"][i]),len(S["desc"][i]))
shutil.rmtree("dist",ignore_errors=True)
ic=Image.open("/home/claude/toolbox/icon-512.png").convert("RGBA")
for t in("edge","firefox"):
    d=f"dist/{t}";shutil.copytree("src",d)
    for s in(16,32,48,128):ic.resize((s,s),Image.LANCZOS).save(f"{d}/icon-{s}.png")
    for i,l in enumerate(L):
        os.makedirs(f"{d}/_locales/{l}");json.dump({k:msg(v[i]) for k,v in S.items()},open(f"{d}/_locales/{l}/messages.json","w"),ensure_ascii=False,indent=1)
    json.dump(man(t=="firefox"),open(f"{d}/manifest.json","w"),indent=1)
    with zipfile.ZipFile(f"dist/shopphoto-kit-{t}-{V}.zip","w",zipfile.ZIP_DEFLATED) as z:
        for r,_,fs in os.walk(d):
            for f in sorted(fs):
                p=os.path.join(r,f);z.write(p,os.path.relpath(p,d))
print("ok",json.dumps(msg(S["feeOut"][0])),json.dumps(msg(S["feeNote"][0])))
