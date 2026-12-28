"""Chinese page for the catalog rewrite pilot (/zh-catalog)."""
import html
import catalog_sample as cs
LAB = [("before","原标题"),("amazon","亚马逊标题"),("hl","Item Highlights（商品亮点）"),("ebay","eBay 标题"),("etsy","Etsy 标题"),("shopify","Shopify 标题"),("de","德国站标题"),("fr","法国站标题"),("es","西班牙站标题")]
FLAGS = {
 "OAK-COL-BRN-M": "尺码只写了 Medium，资料里没有颈围。上传前请补上厘米和英寸范围。",
 "BN-BTL-32-SAG": "“保冷 24 小时、保热 12 小时”属于宣称，要有测试依据才能保留。32 oz 在欧洲站写成 950 ml，请核对包装。转卖的量产商品不符合 Etsy 的原创要求，所以 Etsy 一栏留空。",
 "CASE-16PM-CLR": "资料里没有品牌，而亚马逊要求品牌放在最前，请补上。“Military Grade”已删，有跌落测试报告再加回去。Etsy 一栏留空，原因同上。",
}
def sample():
    e, out = html.escape, []
    for r in (r for r in cs.S if r["sku"] in FLAGS):
        rows = "".join(f'<tr><td>{l}</td><td lang="{k if k in ("de","fr","es") else "en"}">{e(r[k]) or "（留空）"}</td><td>{len(r[k]) or ""}</td></tr>' for k, l in LAB)
        out.append(f'<details class="cs"><summary><strong>{e(r["brand"]) or "没有品牌"}</strong>：<span lang="en">{e(r["amazon"])}</span> <span class="note">（{len(r["before"])} → {len(r["amazon"])} 字符）</span></summary><div class="tablewrap"><table><tr><th>栏目</th><th>内容</th><th>字符数</th></tr>{rows}</table></div><p class="csflag"><strong>上传前核对：</strong>{FLAGS[r["sku"]]}</p></details>')
    assert len(out) == len(FLAGS)
    return "\n".join(out)
BODY = """
<h1>整店标题改写：亚马逊 75 字符，连同多平台、多语言一次做完</h1>
<p class="lead">发来一张商品表，收回一张 Excel：每个商品都有 75 字符以内的亚马逊标题和 125 字符以内的商品亮点，还可以加上 eBay、Etsy、Shopify 标题，以及德、法、西站标题。</p>
<p><a class="btn" href="#join">免费试用</a> <a class="btn secondary" href="#sample">先看样例</a></p>
<p class="note">目前是免费试用阶段，最多 100 个商品，不收款。</p>
<h2>适合谁</h2>
<ul><li>商品多，超过 75 字符的标题要一批一批改的亚马逊卖家</li><li>同一款货还在 eBay、Etsy 或 Shopify 上卖，每个平台标题要求不同的卖家</li><li>要做德、法、西站，直译后标题又超长的卖家</li><li>手上有多个店铺的代运营团队</li></ul>
<h2>你会收到什么</h2>
<ul><li><strong>保留你的 SKU 和 ASIN</strong>，方便对回自己的表格</li><li><strong>按字数限制重写</strong>，不是截断，也不是逐字翻译</li><li><strong>拿不准的地方单独标出来</strong>，比如没有依据的宣称、缺少的尺寸、单位换算</li><li><strong>不需要店铺后台权限</strong>，请不要把账号密码发给我们</li></ul>
<h2>和亚马逊自带的建议有什么不同</h2>
<p>亚马逊会免费给出标题建议。如果你只在一个站点卖、商品也不多，用它就够了。我们做的是另一件事：同一张表里把几个平台、几种语言一起写好，并告诉你哪些要核对。</p>
<h2 id="sample">样例</h2>
<p>下面 3 个商品是虚构的，点开看每一栏。<a href="/catalog-rewrite-sample.csv" download>下载 10 个商品的完整样例（CSV，说明为英文）</a></p>
{SAMPLE}
<h2>怎么写出来的</h2>
<p>初稿由 AI 写，再用程序逐条检查字数、亚马逊不允许的符号和重复用词。德、法、西语目前没有母语者审过，上传前请找懂的人看一遍。我们不承诺排名或销量。</p>
<h2 id="join">申请免费试用</h2>
<div class="card">
<div class="controls"><div><label for="zc-m">在哪些平台和站点卖</label><input id="zc-m" type="text" placeholder="例如：亚马逊美国站、德国站，eBay"></div>
<div><label for="zc-n">大约多少个商品</label><input id="zc-n" type="text" inputmode="numeric" placeholder="例如：300"></div>
<div><label for="zc-l">需要哪些语言</label><input id="zc-l" type="text" placeholder="例如：英语、德语"></div></div>
<p><a class="btn" id="zc-go" href="mailto:{EMAIL}?subject=Catalog%20rewrite%20test">写好邮件，去发送</a> <button class="btn secondary" id="zc-copy" type="button">复制邮件内容</button></p>
<p class="note" id="zc-msg" role="status">点击后会打开你的邮件软件。没有反应的话，复制内容发到 {EMAIL} 。</p>
</div>
<ol><li>我们两个工作日内用中文回复，告诉你要发哪张表</li><li>你发来最多 100 个商品</li><li>收到表格后，我们写好并检查，用邮件发回 Excel</li><li>你告诉我们哪里要改、哪里不好用</li></ol>
<h2>常见问题</h2>
<p><strong>以后怎么收费？</strong>还没定。目前的设想是每个商品约 1 美元，99 美元起。试用不会自动转成收费。</p>
<p><strong>要发什么表？</strong>亚马逊后台的商品报告，或者一张有 SKU 和标题的 Excel 都可以，只有一列标题也行。第一封邮件先不用附表格。</p>
<p><strong>代运营不能外发客户资料怎么办？</strong>不用给客户资料。发 10 到 20 个标题就能看出效果：去掉客户名称和 SKU，品牌换成代号，或者用你们自己的商品。如果合同不允许使用任何外部服务，请不要发客户的资料。</p>
<p><strong>资料安全吗？</strong>表格只用来做你的改写。商品文字会交给 AI 服务写初稿，除此之外不给别人。试用结束后 30 天内删除。详见<a href="/privacy">隐私政策</a>（英文）。</p>
<p><strong>只想先查哪些标题超长？</strong>用<a href="/amazon-title-bulk-checker">整店标题检查</a>（英文界面，免费）。表格只在你的浏览器里处理，不上传。</p>
<style>details.cs{border:1px solid var(--line);border-radius:10px;margin:8px 0;padding:8px 12px}details.cs summary{cursor:pointer}.csflag{background:#fff8db;border-radius:8px;padding:8px 10px}</style>
<script>
(function(){var $=function(i){return document.getElementById(i)};
function text(){return '平台和站点：'+$('zc-m').value.trim()+'\\n商品数量：'+$('zc-n').value.trim()+'\\n需要的语言：'+$('zc-l').value.trim()+'\\n'}
function sync(){$('zc-go').href='mailto:{EMAIL}?subject='+encodeURIComponent('Catalog rewrite test 整店标题改写试用')+'&body='+encodeURIComponent(text())}
['zc-m','zc-n','zc-l'].forEach(function(i){$(i).addEventListener('input',sync)});sync();
$('zc-copy').onclick=function(){var s='收件人：{EMAIL}\\n主题：Catalog rewrite test 整店标题改写试用\\n\\n'+text(),ok=function(){$('zc-msg').textContent='已复制，粘贴到邮件里发给 {EMAIL} 即可。'},no=function(){$('zc-msg').textContent='没能自动复制，请直接写邮件到 {EMAIL} 。'};
if(navigator.clipboard)navigator.clipboard.writeText(s).then(ok,no);else no()};
})();
</script>
"""
def page(email): return BODY.replace("{SAMPLE}", sample()).replace("{EMAIL}", email)
