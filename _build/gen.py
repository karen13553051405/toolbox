import sys, os
root = sys.argv[1]
EMAIL = "13553051405@163.com"
HEAD = """<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title} – ShopPhoto Kit</title><meta name="description" content="{desc}">
<link rel="canonical" href="https://shopphotokit.net/{slug}">
<meta property="og:type" content="website"><meta property="og:site_name" content="ShopPhoto Kit">
<meta property="og:title" content="{title} – ShopPhoto Kit"><meta property="og:description" content="{desc}">
<meta property="og:url" content="https://shopphotokit.net/{slug}"><meta property="og:image" content="https://shopphotokit.net/og.png">
<meta name="twitter:card" content="summary_large_image"><link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="/style.css"></head>
<body><header class="site"><a class="brand" href="/">ShopPhoto Kit</a><nav><a href="/">Resizer</a><a href="/pricing">Pricing</a><a href="/activate">Activate</a><a href="/about">About</a></nav></header>
<main class="{cls}">"""
FOOT = """</main><footer class="site"><div><a href="/pricing">Pricing</a><a href="/terms">Terms</a><a href="/privacy">Privacy</a><a href="/refund">Refunds</a><a href="/about">Contact</a></div><div class="note">Guides: <a href="/etsy-image-size">Etsy</a> <a href="/amazon-image-requirements">Amazon</a> <a href="/shopify-image-size">Shopify</a> <a href="/ebay-photo-size">eBay</a></div><div>© 2026 ShopPhoto Kit</div></footer></body></html>
"""
pages = {
"activate": ("Activate Pro", "Activate your ShopPhoto Kit Pro license key.", "legal", f"""
<h1>Activate Pro</h1>
<p class="lead">Paste the license key from your purchase confirmation or email.</p>
<div class="card">
 <label for="key">License key</label>
 <input id="key" type="text" placeholder="XXXXX-XXXXX-XXXXX-XXXXX" autocomplete="off">
 <p><button id="go" class="btn">Activate</button></p>
 <p id="msg" class="note"></p>
</div>
<p class="note">Don't have a key yet? <a href="/pricing">Get Pro for $19</a>. Lost your key? Email <a href="mailto:{EMAIL}">{EMAIL}</a> with your order email.</p>
<script>
const PRODUCT = 'prod_6rYt5t8qH9je714pVt8z6k';
const msg = t => document.getElementById('msg').textContent = t;
try {{ if (localStorage.getItem('spk_pro') === '1') msg('Pro is already active in this browser.'); }} catch (e) {{}}
document.getElementById('go').onclick = async () => {{
  const key = document.getElementById('key').value.trim();
  if (!key) return msg('Please paste your license key.');
  msg('Checking your key…');
  try {{
    const r = await fetch('https://api.creem.io/v1/client/licenses/activate', {{
      method: 'POST', headers: {{ 'Content-Type': 'application/json' }},
      body: JSON.stringify({{ key, instance_name: 'browser-' + Math.random().toString(36).slice(2, 10) }})
    }});
    if (r.status === 404) return msg('That key was not found. Please check it and try again.');
    if (!r.ok) return msg('Could not check the key right now (error ' + r.status + '). Please try again in a minute.');
    const d = await r.json();
    if (d.product_id !== PRODUCT || d.status !== 'active') return msg('This key is not an active ShopPhoto Kit Pro license.');
    localStorage.setItem('spk_pro', '1'); localStorage.setItem('spk_key', key);
    if (d.instance && d.instance.id) localStorage.setItem('spk_instance', d.instance.id);
    msg('Pro is now active in this browser. Redirecting…');
    setTimeout(() => location.href = '/', 1200);
  }} catch (e) {{ msg('Could not reach the license server. Please check your connection and try again.'); }}
}};
</script>
"""),
"pricing": ("Pricing", "ShopPhoto Kit pricing: free for small batches, one-time payment for Pro.", "", f"""
<h1>Simple pricing</h1>
<p class="lead">Use it free for small batches. Pay once for Pro, with no subscription.</p>
<div class="plans">
 <div class="card"><h3>Free</h3><div class="price">$0</div>
  <ul><li>Up to 10 photos per batch</li><li>All marketplace presets and custom sizes</li><li>JPG, PNG and WebP output</li><li>Download photos one by one</li></ul>
  <a class="btn secondary" href="/">Start resizing</a></div>
 <div class="card"><h3>Pro (lifetime)</h3><div class="price">$19 <span class="note">one-time</span></div>
  <ul><li>Unlimited photos per batch</li><li>Download everything as one ZIP</li><li>All future updates to the resizer</li><li>Email support</li></ul>
  <a class="btn" id="buy" href="https://www.creem.io/product/prod_6rYt5t8qH9je714pVt8z6k">Buy Pro – $19</a>
  <p class="note">Payments are processed securely by our reseller Creem, which handles checkout, invoices and sales tax. After purchase your license key is shown on the confirmation page and sent by email. <a href="/activate">Enter it here</a> to unlock Pro.</p></div>
</div>
<h2>Questions</h2>
<p><strong>Is it a subscription?</strong> No. Pro is a single payment for lifetime access to the resizer.</p>
<p><strong>Can I get a refund?</strong> Yes, within 14 days. See our <a href="/refund">refund policy</a>.</p>
<p><strong>Are my photos uploaded?</strong> No. All processing happens in your browser.</p>
"""),
"terms": ("Terms of Service", "Terms of Service for ShopPhoto Kit.", "legal", f"""
<h1>Terms of Service</h1><p class="note">Last updated: December 17, 2026</p>
<p>These terms govern your use of ShopPhoto Kit (the "Service"), a browser-based tool for resizing product photos, operated by an independent developer ("we", "us"). By using the Service you agree to these terms.</p>
<h2>1. The Service</h2><p>ShopPhoto Kit resizes, pads and crops images inside your web browser. A free tier is available with batch limits. A paid "Pro" license removes those limits and adds ZIP export.</p>
<h2>2. Purchases</h2><p>Our order process is conducted by our online reseller Creem. Creem is the Merchant of Record for all our orders and handles payment, invoicing, and applicable sales tax/VAT. Creem's own terms also apply to your purchase.</p>
<h2>3. License</h2><p>A Pro purchase grants you a personal, non-transferable license to use the Pro features for as long as the Service is offered. You may use the images you create for any lawful commercial or personal purpose. You may not resell, share or publish your license key.</p>
<h2>4. Your content</h2><p>You keep all rights to your photos. Because processing happens on your device, we never receive or store your images. You are responsible for having the rights to the images you process.</p>
<h2>5. Acceptable use</h2><p>Do not use the Service to process unlawful content, attempt to disrupt the Service, or bypass license checks.</p>
<h2>6. Disclaimer</h2><p>The Service is provided "as is" without warranties of any kind. Marketplace image requirements change; it is your responsibility to confirm that your images meet each platform's current rules.</p>
<h2>7. Limitation of liability</h2><p>To the maximum extent permitted by law, our total liability for any claim relating to the Service is limited to the amount you paid us in the 12 months before the claim.</p>
<h2>8. Changes</h2><p>We may update these terms. Material changes will be posted on this page with a new date.</p>
<h2>9. Contact</h2><p>Questions: <a href="mailto:{EMAIL}">{EMAIL}</a></p>
"""),
"privacy": ("Privacy Policy", "Privacy Policy for ShopPhoto Kit.", "legal", f"""
<h1>Privacy Policy</h1><p class="note">Last updated: December 17, 2026</p>
<h2>Your photos</h2><p>Images you open in ShopPhoto Kit are processed locally in your browser. They are never uploaded to our servers or any third party.</p>
<h2>Data we process</h2>
<ul><li><strong>Purchases:</strong> when you buy Pro, Creem (our Merchant of Record) collects your name, email, billing country and payment details to complete the sale. We receive your email and order details from Creem to deliver and support your license. We never see your full card details.</li>
<li><strong>License status:</strong> when you activate Pro, your license key is sent to Creem to check that it is valid, and the result is stored in your browser's local storage.</li>
<li><strong>Hosting logs:</strong> our host, Cloudflare, may process standard technical data such as IP address and browser type to deliver and secure the website.</li>
<li><strong>Support emails:</strong> if you email us, we keep the conversation to help you.</li></ul>
<h2>Analytics and cookies</h2><p>We use Cloudflare Web Analytics to count page views. It does not use cookies or track you across sites. We do not use advertising or tracking cookies.</p>
<h2>Your rights</h2><p>You can ask us to access, correct or delete the personal data we hold about you by emailing <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
<h2>Changes</h2><p>We will post any changes to this policy on this page.</p>
"""),
"refund": ("Refund Policy", "Refund policy for ShopPhoto Kit Pro.", "legal", f"""
<h1>Refund Policy</h1><p class="note">Last updated: December 17, 2026</p>
<p>If ShopPhoto Kit Pro doesn't work for you, email <a href="mailto:{EMAIL}">{EMAIL}</a> within 14 days of purchase with your order email, and we will issue a full refund. No questions asked.</p>
<p>Refunds are processed through Creem, our Merchant of Record, back to your original payment method. Depending on your bank it can take 5–10 business days to appear. After a refund, the license key is deactivated.</p>
<p>Before buying, you can try every preset and setting for free with batches of up to 10 photos.</p>
"""),
"about": ("About & Contact", "About ShopPhoto Kit and how to contact support.", "legal", f"""
<h1>About &amp; Contact</h1>
<p>ShopPhoto Kit is a small, independent tool built for online sellers who are tired of resizing product photos one at a time. It runs entirely in your browser, so it's fast and your photos stay private.</p>
<h2>Contact &amp; support</h2>
<p>Email: <a href="mailto:{EMAIL}">{EMAIL}</a><br>We usually reply within 1–2 business days.</p>
<h2>Purchases</h2>
<p>Pro purchases are handled by Creem, our Merchant of Record. <a href="/pricing">See pricing</a> or <a href="/activate">activate a license key</a>.</p>
"""),
}

def cta(key, label):
    return f'<p><a class="btn" href="/?preset={key}">Resize photos for {label} – free</a></p><p class="note">Runs in your browser. Your photos are never uploaded.</p>'
CHECKED = '<p class="note">Last checked: December 2026. Platforms change their rules, so confirm in the official help pages linked below before you list.</p>'
guides = {
"etsy-image-size": ("Etsy Listing Photo Size Guide (2026)", "What size should Etsy listing photos be? Recommended dimensions, the 635 px search minimum, orientation tips and a free bulk resizer.", "legal", f"""
<h1>Etsy listing photo size: what to use in 2026</h1>
<div class="card"><strong>Quick answer:</strong> make every listing photo at least <strong>2,000 px wide and 2,000 px tall</strong>. A square 2000×2000 photo or a landscape 4:3 photo of 2668×2000 both work well. Make the first photo square or landscape, never portrait.</div>
{CHECKED}
<h2>Etsy photo requirements at a glance</h2>
<table>
<tr><th>Item</th><th>What Etsy says</th></tr>
<tr><td>Recommended size</td><td>At least 2,000 px on both width and height</td></tr>
<tr><td>Smallest first photo</td><td>Under 635 px wide or tall, the listing may show lower in search</td></tr>
<tr><td>First photo orientation</td><td>Landscape or square, so the thumbnail crop keeps your product centred</td></tr>
<tr><td>Not supported</td><td>Animated GIFs; transparent PNG areas display as black</td></tr>
<tr><td>Photos per listing</td><td>Up to 20</td></tr>
</table>
<h2>Why size matters on Etsy</h2>
<p>Etsy crops your first photo into thumbnails of different shapes across search, shop pages and the app. A small or portrait-shaped first photo gets cut awkwardly, and a photo below the minimum can push your listing down in search. Large photos also let shoppers zoom in on details like stitching, texture and engraving, which is often what convinces them to buy.</p>
<h2>How to resize a whole batch for Etsy</h2>
<ol>
<li>Open <a href="/?preset=etsy">ShopPhoto Kit with the Etsy preset</a>.</li>
<li>Drop in all your photos from the shoot.</li>
<li>Choose <em>Fit</em> to keep the whole product with clean white edges, or <em>Fill</em> to crop to the frame.</li>
<li>Click <em>Resize photos</em> and download.</li>
</ol>
{cta("etsy", "Etsy")}
<h2>Tips for better Etsy photos</h2>
<ul>
<li>Leave some space around the product. Etsy crops thumbnails differently in different places, and items that touch the edges get cut off.</li>
<li>Use the same background and framing across a listing so the gallery looks consistent.</li>
<li>Don't upscale a tiny photo to reach 2,000 px. It will look blurry. Reshoot if you can.</li>
<li>Save JPGs at high quality. Etsy compresses on upload, so starting sharp matters.</li>
</ul>
<h2>FAQ</h2>
<p><strong>Is 4:3 or square better for Etsy?</strong> Both work. Square is simplest because it crops cleanly everywhere. Landscape 4:3 gives a wider view in the listing itself.</p>
<p><strong>Can I use a portrait photo?</strong> Yes, but not as the first photo, because thumbnails may cut off the top and bottom.</p>
<h2>Official sources</h2>
<ul><li><a href="https://help.etsy.com/hc/articles/115015663347" rel="nofollow">Etsy Help: Requirements and best practices for images</a></li></ul>
"""),
"amazon-image-requirements": ("Amazon Product Image Requirements (2026)", "Amazon main image rules explained: pixel limits, zoom size, white background, file types, and a free tool to resize product photos in bulk.", "legal", f"""
<h1>Amazon product image requirements, explained</h1>
<div class="card"><strong>Quick answer:</strong> images must be <strong>500 to 10,000 px on the longest side</strong>. Use <strong>at least 1,000 px</strong> so shoppers can zoom; 2000×2000 square is a safe choice. The main image needs a <strong>pure white background</strong> and should show only the product.</div>
{CHECKED}
<h2>Technical requirements for every image</h2>
<table>
<tr><th>Item</th><th>Requirement</th></tr>
<tr><td>Size</td><td>500 to 10,000 px on the longest side</td></tr>
<tr><td>Zoom</td><td>Images larger than 1,000 px enable zoom on the product page</td></tr>
<tr><td>File types</td><td>JPEG, TIFF, PNG or non-animated GIF</td></tr>
<tr><td>Quality</td><td>Clear, with no pixelation or jagged edges</td></tr>
<tr><td>How many</td><td>Amazon recommends at least six images and one video</td></tr>
</table>
<h2>Main image rules</h2>
<p>The main image is the one shown in search results, so Amazon is strict about it:</p>
<ul>
<li>Pure white background (RGB 255, 255, 255).</li>
<li>The actual product, not an illustration or placeholder.</li>
<li>The product should fill most of the frame. Sellers commonly aim for about 85%.</li>
<li>No added text, logos, badges, borders or watermarks.</li>
<li>Show only the product being sold.</li>
</ul>
<p>Images that break these rules can get the listing suppressed from search until you upload a compliant photo. Some categories, such as clothing, have extra rules in Amazon's category style guides.</p>
<h2>Resize to Amazon's size in bulk</h2>
<p>ShopPhoto Kit's Amazon preset makes square 2000×2000 images. Choose <em>Fit</em> with a <em>White</em> background to keep the whole product and fill the edges with pure white.</p>
{cta("amazon", "Amazon")}
<p class="note">Note: the resizer pads with white around your photo. It doesn't remove an existing coloured background from the photo itself.</p>
<h2>FAQ</h2>
<p><strong>Why is my image not zoomable?</strong> It's probably 1,000 px or smaller on the longest side. Upload a larger image.</p>
<p><strong>Should I enlarge a small photo?</strong> Avoid it. Upscaling makes images soft and can look pixelated, which Amazon's quality rules don't allow.</p>
<h2>Official sources</h2>
<ul>
<li><a href="https://sellercentral.amazon.com/gp/help/external/G9FUUH87RBNXGKB7" rel="nofollow">Seller Central: Technical image file requirements</a></li>
<li><a href="https://sellercentral.amazon.com/gp/help/external/GT8RSE9S9NK4LP6Z" rel="nofollow">Seller Central: Image issues</a></li>
</ul>
"""),
"shopify-image-size": ("Shopify Product Image Size Guide (2026)", "The best Shopify product image size, minimum size for zoom, why square works best, and how to resize a whole catalog for free.", "legal", f"""
<h1>Shopify product image size: the practical guide</h1>
<div class="card"><strong>Quick answer:</strong> <strong>2048×2048 px square</strong> is the size most Shopify stores use: sharp enough for zoom and retina screens without slowing pages down. Shopify itself accepts images up to <strong>5000×5000 px (25 megapixels) and 20 MB</strong>. Keep every product image the same shape so your collection grids line up.</div>
{CHECKED}
<h2>Sizes at a glance</h2>
<table>
<tr><th>Item</th><th>Recommendation</th></tr>
<tr><td>Common product image size</td><td>2048×2048 px, square (1:1)</td></tr>
<tr><td>Shopify maximum</td><td>5000×5000 px (25 megapixels) and 20 MB per file</td></tr>
<tr><td>Practical minimum</td><td>About 800×800 px; smaller images look soft when zoomed</td></tr>
</table>
<h2>Why square matters on Shopify</h2>
<p>Most Shopify themes show products in grids. If one product photo is tall and the next is wide, the grid looks uneven and some themes crop them unpredictably. Making every image the same square size keeps collection pages tidy and stops products from getting cut off.</p>
<h2>Resize your whole catalog at once</h2>
<p>Use the Shopify preset to turn mixed photos into consistent 2048×2048 squares. <em>Fit</em> keeps the whole product and adds clean edges; <em>Fill</em> crops to fill the square.</p>
{cta("shopify", "Shopify")}
<h2>Tips</h2>
<ul>
<li>Choose one background colour for the whole store and stick to it.</li>
<li>Use JPG for photos, which gives much smaller files than PNG.</li>
<li>Check your theme's documentation. A few themes recommend a different ratio, such as portrait for fashion.</li>
</ul>
<h2>Official sources</h2>
<ul><li><a href="https://help.shopify.com/en/manual/online-store/images/theme-images" rel="nofollow">Shopify Help Center: Theme images (size and file limits)</a></li></ul>
"""),
"ebay-photo-size": ("eBay Photo Size Requirements (2026)", "eBay listing photo rules: 500 px minimum, the recommended 1600×1600 size, file size limit, and a free bulk photo resizer.", "legal", f"""
<h1>eBay photo size requirements</h1>
<div class="card"><strong>Quick answer:</strong> eBay requires at least <strong>500 px on the longest side</strong> and recommends about <strong>1600×1600 px</strong>. Photos can be up to <strong>12 MB</strong>. Every listing needs at least one photo, and borders aren't allowed.</div>
{CHECKED}
<h2>eBay photo rules at a glance</h2>
<table>
<tr><th>Item</th><th>What eBay says</th></tr>
<tr><td>Minimum size</td><td>500 px on the longest side</td></tr>
<tr><td>Recommended size</td><td>About 1600×1600 px</td></tr>
<tr><td>Maximum upload</td><td>12 MB per photo</td></tr>
<tr><td>Photos required</td><td>At least one per listing</td></tr>
<tr><td>Borders</td><td>Not allowed</td></tr>
</table>
<h2>Why go bigger than the minimum</h2>
<p>eBay shows your first photo in search results and lets buyers zoom on the listing page. A 500 px photo technically passes, but looks soft when enlarged. Around 1600 px gives buyers a sharp, detailed view, which matters most for used items where condition is everything.</p>
<h2>Resize a batch for eBay</h2>
<p>Pick the eBay preset to get 1600×1600 squares. Use <em>Fit</em> with a white background rather than adding a border, because eBay doesn't allow borders.</p>
{cta("ebay", "eBay")}
<h2>Tips</h2>
<ul>
<li>Photograph the actual item, especially for used goods. Stock photos aren't allowed as the main photo for most pre-owned items.</li>
<li>Show scale with a ruler or coin in one of the extra photos.</li>
<li>Use soft, even light to avoid glare and harsh shadows.</li>
</ul>
<h2>Official sources</h2>
<ul>
<li><a href="https://www.ebay.com/help/policies/listing-policies/picture-policy?id=4370" rel="nofollow">eBay: Picture policy</a></li>
<li><a href="https://www.ebay.com/help/selling/listings/adding-pictures-listings?id=4148" rel="nofollow">eBay: Adding pictures to your listings</a></li>
<li><a href="https://www.ebay.com/sellercenter/listings/photo-tips" rel="nofollow">eBay Seller Center: Photo tips</a></li>
</ul>
"""),
}
pages.update(guides)
for slug,(title,desc,cls,body) in pages.items():
    with open(os.path.join(root, slug + ".html"), "w") as f:
        f.write(HEAD.format(title=title, desc=desc, cls=cls, slug=slug) + body + FOOT)
import datetime
today=datetime.date.today().isoformat()
urls=["https://shopphotokit.net/"]+[f"https://shopphotokit.net/{k}" for k in pages]
open(os.path.join(root,"sitemap.xml"),"w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+"".join(f"  <url><loc>{u}</loc><lastmod>{today}</lastmod></url>\n" for u in urls)+"</urlset>\n")
open(os.path.join(root,"robots.txt"),"w").write("User-agent: *\nAllow: /\n\nSitemap: https://shopphotokit.net/sitemap.xml\n")
print("ok")
