import sys,glob,re
from playwright.sync_api import sync_playwright
from PIL import Image
from io import BytesIO
P=glob.glob('/home/claude/store/*mug.jpg')
Image.new("RGB",(700,500),(30,120,200)).save("/tmp/small wide.png")
open("/tmp/bad.jpg","w").write("x")
with sync_playwright() as p:
  for lang in ["en-US","de","fr","es","zh-CN"]:
    c=p.chromium.launch_persistent_context("",headless=True,channel="chromium",viewport={"width":1280,"height":800},args=["--disable-extensions-except=/home/claude/ext/dist/edge","--load-extension=/home/claude/ext/dist/edge","--lang="+lang],env={"LANGUAGE":lang.replace("-","_"),"LANG":lang.replace("-","_")+".UTF-8"})
    pg=c.new_page();pg.goto("chrome://extensions");
    pg.wait_for_timeout(500)
    id=pg.evaluate("chrome.developerPrivate.getExtensionsInfo().then(x=>x.filter(e=>/ShopPhoto/.test(e.name))[0].id)")
    er=[];q=c.new_page();q.on("pageerror",lambda e:er.append(str(e)));q.on("console",lambda m:m.type=="error" and er.append(m.text))
    q.set_viewport_size({"width":380,"height":760});q.goto(f"chrome-extension://{id}/popup.html")
    q.fill("#title","Handmade Blue Ceramic Coffee Mug, Speckled Stoneware, 12 oz, Gift for Coffee Lovers\u200b")
    q.fill("#tags","ceramic mug, blue coffee mug, handmade pottery mug gift, stoneware, ceramic mug")
    q.fill("#price","25");q.fill("#ship","5");q.fill("#cost","10")
    print(lang,q.evaluate("document.documentElement.lang"),q.inner_text("#feeOut"),"|",q.inner_text("#tagOut"),"|",q.inner_text("#meters").replace("\n"," "),"|",q.inner_text("#hid"),q.evaluate("[document.documentElement.scrollWidth,document.body.scrollHeight]"))
    q.click("#clean");assert not q.is_visible("#hid")
    q.fill("#tags","ceramic mug, blue coffee mug, stoneware mug, pottery gift, speckled mug");q.screenshot(path=f"shots/popup-{lang}.png",full_page=True)
    q.reload();assert q.input_value("#price")=="25"
    with c.expect_page() as np:q.click("#open")
    r=np.value;r.on("pageerror",lambda e:er.append(str(e)));r.set_viewport_size({"width":1280,"height":800});r.wait_for_load_state()
    if lang=="en-US":
      r.set_input_files("#file",P+["/tmp/small wide.png","/tmp/bad.jpg"]);r.click("#run");r.locator(".row").nth(4).wait_for();r.wait_for_selector("#run:not([disabled])",timeout=90000)
      print(r.inner_text("#status"),"|",r.inner_text("#warns"))
      for a in r.query_selector_all(".row a"):
        r.wait_for_timeout(150)
        with r.expect_download(timeout=8000) as d:a.click()
        im=Image.open(d.value.path());
        import os
        print(d.value.suggested_filename,im.size,os.path.getsize(d.value.path()))
      r.set_input_files("#file",P*3);print(r.inner_text("#status"));assert len(P)*3>10
    r.set_input_files("#file",P);r.click("#run");r.wait_for_timeout(300);r.wait_for_selector("#run:not([disabled])",timeout=90000)
    r.evaluate("scrollTo(0,0)");r.screenshot(path=f"shots/photos-{lang}.png",full_page=True)
    r.set_viewport_size({"width":390,"height":800});print(r.evaluate("document.documentElement.scrollWidth"),er)
    c.close()
