from playwright.sync_api import sync_playwright
import base64
b=lambda f:"data:image/png;base64,"+base64.b64encode(open(f,"rb").read()).decode()
C={"en-US":("Check titles and tags while you write the listing","Live limits for Amazon, eBay and Etsy, plus a quick Etsy fee estimate."),"de":("Titel und Tags beim Schreiben prüfen","Grenzen für Amazon, eBay und Etsy, dazu eine schnelle Gebührenschätzung."),"fr":("Vérifiez titres et tags en rédigeant","Limites Amazon, eBay et Etsy, avec une estimation rapide des frais."),"es":("Revisa títulos y etiquetas mientras escribes","Límites de Amazon, eBay y Etsy, y un cálculo rápido de tarifas."),"zh-CN":("写商品信息时，随手检查标题和标签","实时显示 Amazon、eBay、Etsy 的字数上限，还能估算 Etsy 费用。")}
F="font-family:system-ui,'Noto Sans CJK SC',sans-serif;"
with sync_playwright() as p:
  br=p.chromium.launch();g=br.new_page()
  def shot(html,w,h,o):
    g.set_viewport_size({"width":w,"height":h});g.set_content(f"<body style=\"margin:0;{F}background:#e9f1ed;color:#1d1d1b\">{html}</body>");g.screenshot(path="store/"+o)
  for l,(a,s) in C.items():
    shot(f'<div style="display:flex;height:800px;align-items:center;gap:80px;padding:0 90px;box-sizing:border-box"><div style="flex:1"><div style="font-size:50px;font-weight:700;line-height:1.15">{a}</div><p style="font-size:23px;line-height:1.5;color:#4b4b46">{s}</p></div><img src="{b(f"shots/popup-{l}.png")}" style="height:740px;border-radius:12px;box-shadow:0 8px 30px #0003"></div>',1280,800,f"{l}-2-popup.png")
    shot(f'<div style="height:800px;overflow:hidden;background:#fafaf7"><img src="{b(f"shots/photos-{l}.png")}" style="width:1280px;display:block"></div>',1280,800,f"{l}-1-photos.png")
  ic=b("/home/claude/toolbox/icon-512.png")
  shot(f'<div style="display:flex;height:280px;align-items:center;gap:22px;padding:0 30px;background:#1f6f5c;color:#fff"><img src="{ic}" style="width:96px;border-radius:20px"><div style="font-size:31px;font-weight:700;line-height:1.2">One photo, sized for every shop</div></div>',440,280,"tile-440x280.png")
  shot(f'<div style="display:flex;height:560px;align-items:center;gap:70px;padding:0 110px;background:#1f6f5c;color:#fff"><img src="{ic}" style="width:230px;border-radius:46px"><div style="font-size:76px;font-weight:700;line-height:1.12">One photo, sized for every shop</div></div>',1400,560,"tile-1400x560.png")
  shot(f'<img src="{ic}" style="width:300px;display:block">',300,300,"logo-300.png")
