import sys, os, re
root = sys.argv[1]
EMAIL = "13553051405@163.com"
HEAD = """<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title} – ShopPhoto Kit</title><meta name="description" content="{desc}">
<link rel="canonical" href="https://shopphotokit.net/{slug}">
<meta property="og:type" content="website"><meta property="og:site_name" content="ShopPhoto Kit">
<meta property="og:title" content="{title} – ShopPhoto Kit"><meta property="og:description" content="{desc}">
<meta property="og:url" content="https://shopphotokit.net/{slug}"><meta property="og:image" content="https://shopphotokit.net/og.png">
<meta name="twitter:card" content="summary_large_image"><link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="manifest" href="/manifest.webmanifest"><meta name="theme-color" content="#1f6f5c">
<link rel="stylesheet" href="/style.css"><script src="/offer.js?v=3" defer></script></head>
<body><header class="site"><a class="brand" href="/">ShopPhoto Kit</a><nav><a href="/">Resizer</a><a href="/pricing">Pricing</a><a href="/activate">Activate</a><a href="/about">About</a></nav></header>
<main class="{cls}">"""
FOOT = """</main><footer class="site"><div><a href="/pricing">Pricing</a><a href="/terms">Terms</a><a href="/privacy">Privacy</a><a href="/refund">Refunds</a><a href="/affiliates">Affiliates</a><a href="/about">Contact</a></div><div class="note">Guides: <a href="/etsy-image-size">Etsy</a> <a href="/amazon-image-requirements">Amazon</a> <a href="/shopify-image-size">Shopify</a> <a href="/ebay-photo-size">eBay</a> <a href="/marketplace-image-sizes">All sizes</a> <a href="/amazon-title-75-characters">Amazon 75-char titles</a> · Tools: <a href="/browser-extension">Browser extension</a> <a href="/etsy-unedited-photo">Etsy unedited photo checker</a> <a href="/multi-marketplace-photos">All marketplaces at once</a> <a href="/etsy-fee-calculator">Etsy fee calculator</a> <a href="/ebay-fee-calculator">eBay fee calculator</a> <a href="/shopify-fee-calculator">Shopify fee calculator</a> <a href="/etsy-thumbnail-crop">Etsy thumbnail preview</a> <a href="/compress-photos-for-etsy">Photo compressor</a> <a href="/watermark-product-photos">Watermark</a> <a href="/square-white-background">White background</a> <a href="/listing-title-checker">Title checker</a> <a href="/amazon-title-bulk-checker">Amazon bulk title checker</a> <a href="/catalog-rewrite">Catalog rewrite pilot</a> <a href="/etsy-title-generator">Etsy title generator</a> <a href="/ebay-title-generator">eBay title generator</a> <a href="/etsy-tag-checker">Etsy tag checker</a> <a href="/product-photo-checker">Photo checker</a> <a href="/rename-product-photos">Photo renamer</a> <a href="/heic-to-jpg">HEIC to JPG</a> <a href="/product-photo-collage">Collage maker</a> <a href="/etsy-banner-size">Etsy banner maker</a> <a href="/amazon-white-background-checker">White background checker</a></div><div>© 2026 ShopPhoto Kit</div></footer></body></html>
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
"pricing": ("Pricing: Pro for $19, Once", "Resize a whole shoot for Etsy, Amazon, Shopify and eBay in one go. $19 once, no subscription, 14-day money-back guarantee. Free for up to 10 photos.", "", f"""
<h1>One shoot, ready for every marketplace</h1>
<p class="lead">With Pro, you drop in the whole shoot once and get one ZIP with a folder for each marketplace, every photo already the right size. Pay once, no subscription.</p>
<p><img src="/sample-sets.webp" width="1600" height="640" alt="One product photo turned into four folders: Etsy, Amazon, Shopify and eBay, each at its own size" style="width:100%;height:auto;border-radius:10px"></p>
<p class="note">Sample picture. Each photo in your batch gets the same set.</p>
<div class="plans">
 <div class="card"><h3>Free</h3><div class="price">$0</div>
  <ul><li>Up to 10 photos per batch</li><li><a href="/heic-to-jpg">HEIC to JPG</a>: 50 photos per batch, with ZIP download</li><li>All marketplace presets and custom sizes</li><li>JPG, PNG and WebP output</li><li>Download photos one by one</li></ul>
  <a class="btn secondary" href="/">Start resizing</a></div>
 <div class="card"><h3>Pro (lifetime)</h3><div class="price" id="price">$19 <span class="note" style="font-weight:400">once, no subscription</span></div>
  <ul><li><strong><a href="/multi-marketplace-photos">Every marketplace at once</a>:</strong> one ZIP with a folder each for Etsy, Amazon, Shopify and eBay</li><li>No limit on photos per batch, on every tool</li><li>ZIP download on every tool, instead of saving photos one by one</li><li>Includes the resizer, compressor, watermark, white background, renamer, Etsy photo checker and every tool we add later</li><li>Email support</li></ul>
  <a class="btn" id="buy" href="https://www.creem.io/product/prod_6rYt5t8qH9je714pVt8z6k">Buy Pro – $19</a>
  <p><strong>14-day money-back guarantee.</strong> If it doesn't suit your shop, email us for a <a href="/refund">refund</a>.</p>
  <p class="note">Secure checkout by Creem, which handles invoices and sales tax. The seller name shown there is chuangjiyuan, our store account. Your license key appears right after payment and is also emailed to you. <a href="/activate">Enter it here</a> to unlock Pro.</p></div>
</div>
<h2>Questions</h2>
<p><strong>Is it a subscription?</strong> No. Pro is a single payment for lifetime access to all ShopPhoto Kit batch tools, including new ones as we add them.</p>
<p><strong>Can I try it first?</strong> Yes. <a href="/multi-marketplace-photos">Run up to 10 photos</a> for free, with the same sizes and quality as Pro. If they look right, Pro does the same for the whole shoot.</p>
<p><strong>Can I use it on more than one device?</strong> Pro is unlocked in the browser where you enter your key. Email us if you need help moving it.</p>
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
<h1>Privacy Policy</h1><p class="note">Last updated: December 26, 2026</p>
<h2>Your photos</h2><p>Images you open in ShopPhoto Kit are processed locally in your browser. They are never uploaded to our servers or any third party. The same goes for listing reports and spreadsheets you open in the bulk title checker.</p>
<h2>Data we process</h2>
<ul><li><strong>Purchases:</strong> when you buy Pro, Creem (our Merchant of Record) collects your name, email, billing country and payment details to complete the sale. We receive your email and order details from Creem to deliver and support your license. We never see your full card details.</li>
<li><strong>License status:</strong> when you activate Pro, your license key is sent to Creem to check that it is valid, and the result is stored in your browser's local storage.</li>
<li><strong>Hosting logs:</strong> our host, Cloudflare, may process standard technical data such as IP address and browser type to deliver and secure the website.</li>
<li><strong>Support emails:</strong> if you email us, we keep the conversation to help you.</li></ul>
<h2>Browser extension</h2><p>The ShopPhoto Kit extension processes photos on your device. It collects and sends no data. The title, tags and prices you type are saved only in your browser so they are still there when you reopen it.</p>
<h2>Catalog rewrite pilot</h2><p>If you join the pilot, you email us details about your shop and, later, a listing report. We use them only to make and discuss your rewrite, don't share them, and delete them within 30 days of the pilot ending. Drafts may be written with an AI service, which receives only the listing text needed for that.</p>
<h2>Analytics and cookies</h2><p>We use Cloudflare Web Analytics to count page views. It does not use cookies or track you across sites. We do not use advertising or tracking cookies.</p><p>The home page footer shows a small badge image from neeed.directory, a product directory that lists us. When it loads, that site receives your IP address, as with any image on the web. No photos are sent.</p>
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
<p><strong>New since October 2026:</strong> most Etsy listings also need at least one unedited photo of the real item. You can still crop, resize, watermark or convert that photo, as long as no AI tool does it. <a href="/etsy-unedited-photo">See the rule and check your photos</a>.</p>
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
<p><strong>Is 4:3 or square better for Etsy?</strong> Etsy allows either for the first photo, but its help page leans towards landscape and asks for enough border that the photo can be cropped to square, portrait and landscape thumbnails without cutting the product. A landscape 4:3 photo with the product centred is the safest choice. You can check any photo with our <a href="/etsy-thumbnail-crop">Etsy thumbnail crop preview</a>.</p>
<p><strong>Can I use a portrait photo?</strong> Yes, but not as the first photo, because thumbnails may cut off the top and bottom.</p>
<p><strong>What size is an Etsy shop banner?</strong> Etsy recommends 1600 × 400 px for the big banner (minimum 1200 × 300) and 500 × 500 px for the shop icon. <a href="/etsy-banner-size">Make your banner and icon here</a>.</p>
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
<li>Pure white background (RGB 255, 255, 255). <a href="/amazon-white-background-checker">Check whether yours is</a>.</li>
<li>The actual product, not an illustration or placeholder.</li>
<li>The product should fill most of the frame. Sellers commonly aim for about 85%.</li>
<li>No added text, logos, badges, borders or watermarks.</li>
<li>Show only the product being sold.</li>
</ul>
<p>Images that break these rules can get the listing suppressed from search until you upload a compliant photo. Some categories, such as clothing, have extra rules in Amazon's category style guides.</p>
<h2>Resize to Amazon's size in bulk</h2>
<p>ShopPhoto Kit's Amazon preset makes square 2000×2000 images. Choose <em>Fit</em> with a <em>White</em> background to keep the whole product and fill the edges with pure white.</p>
{cta("amazon", "Amazon")}
<p class="note">Note: the resizer pads with white around your photo. It doesn't remove an existing coloured background from the photo itself. To trim borders, clean an off-white backdrop to pure white and make the product fill 85% of a square, use the <a href="/square-white-background">square white background tool</a>.</p>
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
<p>Setting prices next? The <a href="/shopify-fee-calculator">Shopify fee calculator</a> shows card fees by plan, your profit per order and which plan is cheapest at your volume.</p>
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
<p>Pricing the item next? The <a href="/ebay-fee-calculator">eBay fee calculator</a> shows what eBay takes in your category and your break-even price.</p>
<p>Writing the listing? The <a href="/ebay-title-generator">eBay title generator</a> builds an 80-character title from brand, model and details and flags what eBay says can hurt your ranking.</p>
<h2>Official sources</h2>
<ul>
<li><a href="https://www.ebay.com/help/policies/listing-policies/picture-policy?id=4370" rel="nofollow">eBay: Picture policy</a></li>
<li><a href="https://www.ebay.com/help/selling/listings/adding-pictures-listings?id=4148" rel="nofollow">eBay: Adding pictures to your listings</a></li>
<li><a href="https://www.ebay.com/sellercenter/listings/photo-tips" rel="nofollow">eBay Seller Center: Photo tips</a></li>
</ul>
"""),
"marketplace-image-sizes": ("Marketplace Product Image Size Cheat Sheet (2026)", "Etsy, Amazon, Shopify and eBay product photo sizes side by side: minimums, recommended sizes, file limits and photo counts, with links to each official rule.", "legal", f"""
<h1>Product image sizes for every marketplace, side by side</h1>
<div class="card"><strong>Quick answer:</strong> if you sell on several marketplaces, a <strong>2000×2000 px square</strong> photo works almost everywhere. It meets Etsy's 2,000 px recommendation, enables zoom on Amazon, and is well above eBay's 500 px minimum. Shopify stores commonly use 2048×2048.</div>
{CHECKED}
<h2>The cheat sheet</h2>
<div class="tablewrap"><table>
<tr><th>Marketplace</th><th>Minimum</th><th>Recommended</th><th>Limits</th><th>Photos per listing</th><th>Our preset</th></tr>
<tr><td><a href="/etsy-image-size">Etsy</a></td><td>First photo under 635 px may rank lower in search</td><td>At least 2,000 px wide and tall</td><td>No animated GIFs; transparency shows as black</td><td>Up to 20</td><td><a href="/?preset=etsy">2000×2000</a></td></tr>
<tr><td><a href="/amazon-image-requirements">Amazon</a></td><td>500 px on the longest side</td><td>Over 1,000 px for zoom; 2000×2000 is a safe choice</td><td>Up to 10,000 px; JPEG, TIFF, PNG or non-animated GIF; pure white main image</td><td>At least 6 recommended</td><td><a href="/?preset=amazon">2000×2000</a></td></tr>
<tr><td><a href="/shopify-image-size">Shopify</a></td><td>No hard minimum; about 800 px looks soft when zoomed</td><td>2048×2048 is the common choice</td><td>5000×5000 px (25 MP) and 20 MB</td><td>Depends on your theme</td><td><a href="/?preset=shopify">2048×2048</a></td></tr>
<tr><td><a href="/ebay-photo-size">eBay</a></td><td>500 px on the longest side</td><td>About 1600×1600</td><td>12 MB per photo; no borders</td><td>At least 1 required</td><td><a href="/?preset=ebay">1600×1600</a></td></tr>
</table></div>
<p class="note">"Recommended" means what the platform itself recommends, except Shopify's 2048 px, which is common practice rather than an official Shopify number.</p>
<h2>One photo set for every marketplace</h2>
<p><strong>Want separate sets instead?</strong> The <a href="/multi-marketplace-photos">all-marketplaces tool</a> turns one batch into a correctly sized folder for each site.</p>
<p>Most multi-channel sellers shoot once and list everywhere. The simplest workflow:</p>
<ol>
<li>Shoot or export your originals as large as your camera allows.</li>
<li>Make a square 2000×2000 set. It fits Etsy, Amazon and eBay without any further changes.</li>
<li>If your Shopify theme looks best at 2048 px, make a second set with the Shopify preset. It takes seconds.</li>
<li>For Amazon main images, use a pure white background, and use <em>Fit</em> with white padding so nothing gets cropped.</li>
</ol>
<p><a class="btn" href="/">Resize a batch for free</a></p>
<p class="note">Runs in your browser. Your photos are never uploaded.</p>
<h2>Common mistakes</h2>
<ul>
<li><strong>Mixing shapes in one listing.</strong> Thumbnails crop differently on each platform. Keeping every photo square avoids surprises.</li>
<li><strong>Upscaling small photos.</strong> Stretching a 600 px photo to 2,000 px meets the number but looks blurry. Reshoot instead.</li>
<li><strong>Adding borders or text to the main photo.</strong> eBay doesn't allow borders, and Amazon doesn't allow text, logos or badges on the main image.</li>
<li><strong>Huge PNG files.</strong> For photos, high-quality JPG gives much smaller files with no visible difference.</li>
</ul>
<h2>What about Poshmark, Mercari and Depop?</h2>
<p>These resale apps don't publish pixel requirements. Their help pages focus on photo count instead: Mercari allows up to 12 photos per listing, and Depop allows up to 4 photos and a video in the app, or up to 8 photos on the web. Square photos are the safe choice for all three. Poshmark tested a switch from square to portrait photos in late 2025, so check how your covershot looks after uploading.</p>
<h2>Official sources</h2>
<ul>
<li><a href="https://help.etsy.com/hc/articles/115015663347" rel="nofollow">Etsy Help: Requirements and best practices for images</a></li>
<li><a href="https://sellercentral.amazon.com/gp/help/external/G9FUUH87RBNXGKB7" rel="nofollow">Amazon Seller Central: Technical image file requirements</a></li>
<li><a href="https://help.shopify.com/en/manual/online-store/images/theme-images" rel="nofollow">Shopify Help Center: Theme images</a></li>
<li><a href="https://www.ebay.com/help/policies/listing-policies/picture-policy?id=4370" rel="nofollow">eBay: Picture policy</a></li>
<li><a href="https://www.mercari.com/us/help_center/article/451" rel="nofollow">Mercari: Creating a listing</a></li>
<li><a href="https://depophelp.zendesk.com/hc/en-gb/articles/360032716413-Listing-on-Depop" rel="nofollow">Depop Help: How to list an item</a></li>
</ul>
"""),
}
CALC = r"""
<h1>Etsy fee calculator</h1>
<p class="lead">See exactly what Etsy takes from a sale and what you keep. Works for US, UK, Canada, Australia and EU shops. Nothing is sent anywhere: the maths runs in your browser.</p>
<div class="card">
<div class="controls">
<div><label for="c">Your shop's payment account</label><select id="c">
<option value="us">United States (USD)</option><option value="uk">United Kingdom (GBP)</option><option value="ca">Canada (CAD)</option><option value="au">Australia (AUD)</option><option value="eu">Eurozone, e.g. Germany, France (EUR)</option></select></div>
<div><label for="intl">Buyer location</label><select id="intl"><option value="0">Domestic</option><option value="1">International</option></select></div>
<div><label for="price">Item price</label><input id="price" type="number" min="0" step="0.01" value="25"></div>
<div><label for="ship">Shipping you charge</label><input id="ship" type="number" min="0" step="0.01" value="5"></div>
<div><label for="gift">Gift wrap you charge</label><input id="gift" type="number" min="0" step="0.01" value="0"></div>
<div><label for="tax">Sales tax / VAT collected on the order</label><input id="tax" type="number" min="0" step="0.01" value="0"></div>
<div><label for="cost">Your cost to make the item</label><input id="cost" type="number" min="0" step="0.01" value="6"></div>
<div><label for="shipcost">Your actual shipping cost</label><input id="shipcost" type="number" min="0" step="0.01" value="4.5"></div>
<div><label for="lst">Listing fee (in your currency)</label><input id="lst" type="number" min="0" step="0.01" value="0.20"></div>
<div><label for="ads">Offsite Ads</label><select id="ads"><option value="0">This sale didn't come from an Offsite Ad</option><option value="0.15">Offsite Ads sale, 15%</option><option value="0.12">Offsite Ads sale, 12% (shops over $10k/year)</option></select></div>
<div><label for="fx">Listing currency differs from payment account?</label><select id="fx"><option value="0">No</option><option value="0.025">Yes, add 2.5% conversion</option></select></div>
<div><label for="rof">Regulatory operating fee %, if your country has one</label><input id="rof" type="number" min="0" step="0.01" value="0"></div>
</div>
</div>
<h2>Result</h2>
<div class="tablewrap"><table id="out"></table></div>
<p class="note" id="hint"></p>
<h2>How the calculation works</h2>
<ul>
<li><strong>Listing fee:</strong> $0.20 USD per listing, charged when you list or renew (listings auto-renew every four months or when an item sells). Shops outside the US pay the equivalent in their currency, so adjust the field above.</li>
<li><strong>Transaction fee:</strong> 6.5% of the item price plus shipping and gift wrap. US sellers don't pay it on sales tax; sellers elsewhere pay it on the price including VAT.</li>
<li><strong>Payment processing:</strong> a percentage of the whole order, including shipping and tax, plus a flat fee. US 3% + $0.25. UK 4% + £0.20. Eurozone 4% + €0.30. Canada and Australia 3% + 0.25 for domestic orders and 4% + 0.25 for international ones (Canada counts US buyers as domestic).</li>
<li><strong>Offsite Ads:</strong> 15% of the order total, or 12% once your shop passes $10,000 in yearly sales. Capped at $100 per order. You only pay it when a buyer clicked an Etsy ad on another site and bought within 30 days.</li>
<li><strong>Currency conversion:</strong> 2.5% when your listing currency is different from your payment account currency.</li>
<li><strong>Regulatory operating fee:</strong> a small percentage charged to shops in some countries. Etsy lists the current countries and rates in its help centre.</li>
</ul>
<p class="note">VAT on Etsy's own fees, Etsy Ads (on-site), shipping labels bought through Etsy and Share &amp; Save credits are not included. Fee figures last checked December 2026.</p>
<h2>Better photos sell for more</h2>
<p>Once your numbers work, make sure your listing photos do too. Etsy recommends photos at least 2,000 px wide and tall. <a href="/etsy-image-size">Read the Etsy photo size guide</a> or <a href="/?preset=etsy">resize a batch for Etsy for free</a>.</p>
<h2>Official sources</h2>
<ul>
<li><a href="https://www.etsy.com/legal/fees/" rel="nofollow">Etsy Fees &amp; Payments Policy</a></li>
<li><a href="https://www.etsy.com/legal/etsy-payments/" rel="nofollow">Etsy Payments Policy (processing fees by country)</a></li>
<li><a href="https://help.etsy.com/hc/en-us/articles/115015628847" rel="nofollow">Etsy Help: Payment processing fees</a></li>
</ul>
<script>
(function(){
var P={us:{p:.03,f:.25,s:'$',taxFree:true,cur:'USD'},uk:{p:.04,f:.20,s:'£',cur:'GBP'},ca:{p:.03,pi:.04,f:.25,s:'C$',cur:'CAD'},au:{p:.03,pi:.04,f:.25,s:'A$',cur:'AUD'},eu:{p:.04,f:.30,s:'€',cur:'EUR'}};
var ids=['c','intl','price','ship','gift','tax','cost','shipcost','lst','ads','fx','rof'];
function v(id){var x=parseFloat(document.getElementById(id).value);return isNaN(x)||x<0?0:x}
function calc(){
 var c=document.getElementById('c').value,k=P[c],intl=document.getElementById('intl').value==='1';
 var price=v('price'),ship=v('ship'),gift=v('gift'),tax=v('tax');
 var sub=price+ship+gift, gross=sub+tax;
 var txBase=k.taxFree?sub:sub+tax;
 var tx=txBase*.065;
 var pp=(intl&&k.pi?k.pi:k.p), proc=gross*pp+k.f;
 var adsRate=parseFloat(document.getElementById('ads').value), ads=Math.min(sub*adsRate,100);
 var fx=sub*parseFloat(document.getElementById('fx').value);
 var rof=sub*v('rof')/100;
 var lst=v('lst');
 var fees=lst+tx+proc+ads+fx+rof;
 var received=sub-fees; // tax is passed through
 var profit=received-v('cost')-v('shipcost');
 var s=k.s;function m(x){return (x<0?'−':'')+s+Math.abs(x).toFixed(2)}
 var rows=[['Buyer pays (incl. tax)',m(gross)],['Listing fee',m(-lst)],['Transaction fee (6.5%)',m(-tx)],['Payment processing ('+(pp*100)+'% + '+s+k.f.toFixed(2)+')',m(-proc)]];
 if(ads)rows.push(['Offsite Ads ('+adsRate*100+'%'+(sub*adsRate>100?', capped; Etsy caps at $100 USD':'')+')',m(-ads)]);
 if(fx)rows.push(['Currency conversion (2.5%)',m(-fx)]);
 if(rof)rows.push(['Regulatory operating fee',m(-rof)]);
 rows.push(['<strong>Total Etsy fees</strong>','<strong>'+m(-fees)+'</strong>']);
 rows.push(['Fees as % of item + shipping',sub?(fees/sub*100).toFixed(1)+'%':'–']);
 rows.push(['Your costs (item + shipping)',m(-(v('cost')+v('shipcost')))]);
 rows.push(['<strong>Profit per sale</strong>','<strong>'+m(profit)+'</strong>']);
 rows.push(['Profit margin',sub?(profit/sub*100).toFixed(1)+'%':'–']);
 document.getElementById('out').innerHTML=rows.map(function(r){return '<tr><td>'+r[0]+'</td><td style="text-align:right">'+r[1]+'</td></tr>'}).join('');
 // break-even item price
 var costs=v('cost')+v('shipcost')+lst+k.f;
 var r=.065+pp+adsRate+parseFloat(document.getElementById('fx').value)+v('rof')/100;
 var be=(costs-ship-gift+(ship+gift)*r+(k.taxFree?0:0))/(1-r);
 document.getElementById('hint').textContent=(r<1&&be>0?'Break-even item price at this shipping charge: about '+m(be)+' (ignoring tax). ':'')+'Sales tax/VAT is collected for the government and passed through, so it is not counted as your income.';
}
ids.forEach(function(id){var e=document.getElementById(id);e.addEventListener('input',calc);e.addEventListener('change',calc)});
calc();
})();
</script>
"""
guides["etsy-fee-calculator"]=("Etsy Fee Calculator (2026): See What You Keep per Sale", "Free Etsy fee calculator for US, UK, Canada, Australia and EU shops: listing, transaction, payment processing and Offsite Ads fees, profit and break-even price.", "legal", CALC)
THUMB = r"""
<h1>Etsy thumbnail crop preview</h1>
<p class="lead">Drop in your first listing photo and see how it looks when it is cropped to the thumbnail shapes Etsy uses. If the product gets cut off in any of them, add more space around it before you upload. Your photo stays in your browser.</p>
<p class="note"><strong>New Etsy rule:</strong> most listings need one unedited photo of the real item. Resizing, cropping and watermarks are allowed without AI. <a href="/etsy-unedited-photo">Check your photos</a>.</p>
<div class="card">
<label for="tf" class="drop" id="tdrop">Drop your first listing photo here or click to choose</label>
<input id="tf" type="file" accept="image/*" style="display:none">
<p class="note" id="tinfo"></p>
<div class="thumbs" id="tgrid"></div>
<p class="note">The dashed box shows a safe zone that sits inside every crop above. Keep the whole product inside it.</p>
</div>
<h2>Why Etsy thumbnails get cropped</h2>
<p>Etsy uses your first photo as the thumbnail in search results, category pages, your shop page and the apps. It does not show that thumbnail at one fixed shape: sellers see square, landscape and portrait crops in different places. Etsy does not publish the exact ratios, so the shapes in this preview (square 1:1, landscape 4:3 and 5:4, portrait 3:4) are the common ones sellers report, not official numbers.</p>
<h2>What Etsy recommends</h2>
<ul>
<li>Photos at least 2,000 px wide and tall. A first photo under 635 px may show lower in search.</li>
<li>The first photo should be landscape or square, and it sets the shape of the photos that follow.</li>
<li>Leave enough border that the photo can be cropped to square, portrait and landscape thumbnails without losing part of the product.</li>
<li>After uploading, use the thumbnail adjustment tool in the listing editor to check and fine-tune the crop.</li>
</ul>
<h2>How to fix a photo that gets cut off</h2>
<ol>
<li>Reshoot with the camera a little further back, or</li>
<li>Add space around the existing photo: open the <a href="/?preset=etsy">resizer with the Etsy preset</a>, choose <em>Landscape 4:3</em> and <em>Fit</em>, and pick a background that matches your photo. The product ends up centred with room on every side.</li>
<li>Run the result through this preview again.</li>
</ol>
<h2>Official source</h2>
<ul><li><a href="https://help.etsy.com/hc/articles/115015663347" rel="nofollow">Etsy Help: Requirements and best practices for images</a></li></ul>
<style>.drop{display:block;border:2px dashed var(--line);border-radius:12px;padding:28px;text-align:center;cursor:pointer}.thumbs{display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:14px;margin-top:14px}.thumbs figure{margin:0}.thumbs canvas{width:100%;height:auto;border:1px solid var(--line);border-radius:8px;background:#f4f4f4}.thumbs figcaption{font-size:13px;color:var(--muted);margin-top:4px}</style>
<script>
(function(){
var shapes=[['Square 1:1',1,1],['Landscape 4:3',4,3],['Landscape 5:4',5,4],['Portrait 3:4',3,4]];
var inp=document.getElementById('tf'),drop=document.getElementById('tdrop');
function load(file){if(!file||!/^image\//.test(file.type))return;var u=URL.createObjectURL(file),img=new Image();img.onload=function(){draw(img);URL.revokeObjectURL(u)};img.src=u}
inp.addEventListener('change',function(){load(inp.files[0])});
drop.addEventListener('dragover',function(e){e.preventDefault()});
drop.addEventListener('drop',function(e){e.preventDefault();load(e.dataTransfer.files[0])});
function crop(W,H,a,b){var r=a/b;return W/H>r?{w:H*r,h:H}:{w:W,h:W/r}}
function draw(img){
 var W=img.naturalWidth,H=img.naturalHeight,g=document.getElementById('tgrid');g.innerHTML='';
 var msg=W+' × '+H+' px. ';
 if(Math.min(W,H)<635)msg+='This is under 635 px on one side, so Etsy may show it lower in search. ';
 else if(Math.min(W,H)<2000)msg+='Etsy recommends at least 2,000 px on both sides. ';
 if(H>W)msg+='This photo is portrait. Etsy recommends a landscape or square first photo.';
 document.getElementById('tinfo').textContent=msg;
 // safe zone = intersection of all centred crops
 var sw=W,sh=H;shapes.forEach(function(s){var c=crop(W,H,s[1],s[2]);sw=Math.min(sw,c.w);sh=Math.min(sh,c.h)});
 shapes.forEach(function(s){
  var c=crop(W,H,s[1],s[2]),x=(W-c.w)/2,y=(H-c.h)/2,cw=300,ch=Math.round(cw*c.h/c.w);
  var cv=document.createElement('canvas');cv.width=cw;cv.height=ch;var k=cv.getContext('2d');
  k.drawImage(img,x,y,c.w,c.h,0,0,cw,ch);
  var sc=cw/c.w;k.setLineDash([6,4]);k.lineWidth=2;k.strokeStyle='rgba(220,38,38,.9)';
  k.strokeRect((W-sw)/2*sc-x*sc+1,(H-sh)/2*sc-y*sc+1,sw*sc-2,sh*sc-2);
  var f=document.createElement('figure');f.appendChild(cv);var cap=document.createElement('figcaption');cap.textContent=s[0];f.appendChild(cap);g.appendChild(f);
 });
}
})();
</script>
"""
guides["etsy-thumbnail-crop"]=("Etsy Thumbnail Crop Preview: See How Your First Photo Gets Cropped", "Free tool: upload your first Etsy listing photo and preview the square, landscape and portrait thumbnail crops, with a safe zone so your product never gets cut off.", "legal", THUMB)
COMPRESS = r"""
<h1>Compress product photos to under 1 MB</h1>
<p class="lead">Shrink a whole batch of listing photos below a target file size, keeping them as sharp as possible. Etsy warns that images over 1 MB may not finish uploading on slower connections. Everything runs in your browser; your photos are never uploaded.</p>
<p class="note"><strong>New Etsy rule:</strong> most listings need one unedited photo of the real item. Resizing, cropping and watermarks are allowed without AI. <a href="/etsy-unedited-photo">Check your photos</a>.</p>
<div class="card">
<div id="drop" class="drop" tabindex="0">Drop product photos here or click to choose (JPG, PNG, WebP)</div>
<input id="file" type="file" accept="image/*" multiple hidden>
<div class="controls">
<div><label for="target">Target file size</label><select id="target"><option value="1000">Under 1 MB (Etsy)</option><option value="500">Under 500 KB</option><option value="2000">Under 2 MB</option><option value="300">Under 300 KB (web / email)</option></select></div>
<div><label for="maxside">Longest side</label><select id="maxside"><option value="0">Keep original size</option><option value="3000">At most 3000 px</option><option value="2000" selected>At most 2000 px (Etsy recommended minimum)</option><option value="1600">At most 1600 px</option></select></div>
<div><label for="bgc">Background for transparent PNGs</label><select id="bgc"><option value="#ffffff">White</option><option value="#f2f2f2">Light grey</option><option value="#000000">Black</option></select></div>
</div>
<button id="run" class="btn" disabled>Compress photos</button>
<button id="zip" class="btn secondary" disabled>Download all as ZIP (Pro)</button>
<p id="status" class="note" aria-live="polite"></p>
<div id="grid" class="grid"></div>
</div>
<p class="note">Free: up to 10 photos per batch, downloaded one by one. <a href="/pricing">Pro</a> unlocks unlimited batches and ZIP download on every ShopPhoto Kit tool. Already bought? <a href="/activate">Activate your key</a>.</p>
<h2>How it works</h2>
<p>The tool saves each photo as a JPG and searches for the highest quality setting that still fits under your target. If a photo can't get under the target at a reasonable quality, it is scaled down a little and tried again, so you never get a blocky, over-compressed image. Photos that are already small enough are re-saved at high quality, without enlarging them.</p>
<h2>Why file size matters for listings</h2>
<ul>
<li><strong>Etsy:</strong> recommends photos at least 2,000 px on each side, and warns that images over 1 MB may not finish uploading on a slower connection. A 2000 px JPG at good quality usually fits comfortably under 1 MB.</li>
<li><strong>Shopify:</strong> accepts up to 20 MB, but smaller files make your store load faster, especially on phones.</li>
<li><strong>eBay:</strong> allows up to 12 MB per photo, so compression is mainly about upload speed.</li>
</ul>
<p>Need a specific size too? <a href="/">Resize a batch</a> for Etsy, Amazon, Shopify or eBay first, then compress here.</p>
<h2>Official sources</h2>
<ul>
<li><a href="https://help.etsy.com/hc/articles/115015663347" rel="nofollow">Etsy Help: Requirements and best practices for images</a></li>
<li><a href="https://help.shopify.com/en/manual/online-store/images/theme-images" rel="nofollow">Shopify Help Center: Theme images</a></li>
<li><a href="https://www.ebay.com/help/policies/listing-policies/picture-policy?id=4370" rel="nofollow">eBay: Picture policy</a></li>
</ul>
<script src="https://cdnjs.cloudflare.com/ajax/libs/jszip/3.10.1/jszip.min.js"></script>
<script>
(function(){
var FREE_LIMIT=10;function isPro(){try{return localStorage.getItem('spk_pro')==='1'}catch(e){return false}}
function $(i){return document.getElementById(i)}
var files=[],outputs=[],drop=$('drop'),input=$('file');
drop.onclick=function(){input.click()};drop.onkeydown=function(e){if(e.key==='Enter'||e.key===' ')input.click()};
drop.ondragover=function(e){e.preventDefault();drop.classList.add('over')};drop.ondragleave=function(){drop.classList.remove('over')};
drop.ondrop=function(e){e.preventDefault();drop.classList.remove('over');add(e.dataTransfer.files)};input.onchange=function(){add(input.files)};
function add(list){files=[].slice.call(list).filter(function(f){return f.type.indexOf('image/')===0});outputs=[];$('grid').innerHTML='';$('zip').disabled=true;
 var m=files.length+' photo(s) selected.';if([].some.call(list,function(f){return /\.(heic|heif)$/i.test(f.name)||/hei[cf]/i.test(f.type)}))m+=' Have iPhone HEIC photos? Most browsers except Safari can\'t open them: <a href="/heic-to-jpg">convert them to JPG first</a>.';if(!isPro()&&files.length>FREE_LIMIT)m+=' The free version processes the first '+FREE_LIMIT+'. <a href="/pricing">Go Pro</a> for unlimited.';$('status').innerHTML=m;$('run').disabled=!files.length}
function load(f){return new Promise(function(res,rej){var u=URL.createObjectURL(f),i=new Image();i.onload=function(){res(i);URL.revokeObjectURL(u)};i.onerror=function(){rej(new Error('Could not read '+f.name));URL.revokeObjectURL(u)};i.src=u})}
function enc(img,w,h,bg,q){var c=document.createElement('canvas');c.width=w;c.height=h;var x=c.getContext('2d');x.fillStyle=bg;x.fillRect(0,0,w,h);x.imageSmoothingQuality='high';x.drawImage(img,0,0,w,h);return new Promise(function(r){c.toBlob(r,'image/jpeg',q)})}
async function squeeze(img,limit,maxSide,bg){
 var w=img.naturalWidth,h=img.naturalHeight,s=maxSide&&Math.max(w,h)>maxSide?maxSide/Math.max(w,h):1;
 for(var round=0;round<6;round++){
  var W=Math.max(1,Math.round(w*s)),H=Math.max(1,Math.round(h*s));
  var hi=await enc(img,W,H,bg,0.92);if(hi.size<=limit)return{b:hi,W:W,H:H,q:0.92};
  var lo=0.5,up=0.92,best=null;
  for(var k=0;k<7;k++){var q=(lo+up)/2,b=await enc(img,W,H,bg,q);if(b.size<=limit){best={b:b,W:W,H:H,q:q};lo=q}else up=q}
  if(best&&best.q>=0.6)return best;
  s*=0.85;
 }
 return best||{b:hi,W:W,H:H,q:0.92};
}
function kb(n){return n>=1e6?(n/1e6).toFixed(2)+' MB':Math.round(n/1e3)+' KB'}
$('run').onclick=async function(){
 var limit=+$('target').value*1000,maxSide=+$('maxside').value,bg=$('bgc').value,batch=isPro()?files:files.slice(0,FREE_LIMIT),before=0,after=0;
 $('run').disabled=true;outputs=[];$('grid').innerHTML='';var used={},failed=[];
 for(var i=0;i<batch.length;i++){$('status').textContent='Compressing '+(i+1)+' of '+batch.length+'…';
  try{var img=await load(batch[i]),r=await squeeze(img,limit,maxSide,bg),name=batch[i].name.replace(/\.[^.]+$/,'')+'-'+r.W+'x'+r.H+'.jpg';
   before+=batch[i].size;after+=r.b.size;var nm=name,dot=nm.lastIndexOf('.');for(var z=2;used[name];z++)name=nm.slice(0,dot)+'-'+z+nm.slice(dot);used[name]=1;outputs.push({name:name,blob:r.b});var u=URL.createObjectURL(r.b),d=document.createElement('div');d.className='thumb';
   d.innerHTML='<img src="'+u+'" alt=""><a href="'+u+'" download="'+name+'">Download</a><br>'+kb(batch[i].size)+' → <strong>'+kb(r.b.size)+'</strong>'+(r.b.size>limit?' <span class="warn">(still above target)</span>':'');$('grid').appendChild(d)}
  catch(e){failed.push(batch[i].name)}}
 $('status').innerHTML='Done: '+outputs.length+' photo(s), '+kb(before)+' → '+kb(after)+'.'+(isPro()?'':' Download each one below, or <a href="/pricing">go Pro</a> to get them all as one ZIP.');
 if(failed.length)$('status').append(' Skipped, could not open: '+failed.join(', ')+'.');
 $('run').disabled=false;$('zip').disabled=!outputs.length};
$('zip').onclick=async function(){if(!isPro()){location.href='/pricing';return}var z=new JSZip();outputs.forEach(function(o){z.file(o.name,o.blob)});var b=await z.generateAsync({type:'blob'}),a=document.createElement('a');a.href=URL.createObjectURL(b);a.download='shopphoto-kit-compressed.zip';a.click()};
})();
</script>
"""
guides["compress-photos-for-etsy"]=("Compress Product Photos Under 1 MB for Etsy (Free, Batch)", "Free batch photo compressor for Etsy, Shopify and eBay sellers: shrink listing photos under 1 MB or any target size in your browser, keeping them sharp.", "legal", COMPRESS)
WATERMARK = r"""
<h1>Batch watermark product photos</h1>
<p class="lead">Add your shop name or logo to a whole batch of product photos in one go. Choose the position, size and opacity, or tile it across the photo. Everything runs in your browser; your photos are never uploaded.</p>
<p class="note"><strong>New Etsy rule:</strong> most listings need one unedited photo of the real item. Resizing, cropping and watermarks are allowed without AI. <a href="/etsy-unedited-photo">Check your photos</a>.</p>
<div class="card">
<div id="drop" class="drop" tabindex="0">Drop product photos here or click to choose (JPG, PNG, WebP)</div>
<input id="file" type="file" accept="image/*" multiple hidden>
<div class="controls">
<div><label for="kind">Watermark type</label><select id="kind"><option value="text">Text</option><option value="logo">Logo image</option></select></div>
<div id="textBox"><label for="wtext">Watermark text</label><input id="wtext" type="text" value="© Your Shop Name" maxlength="80"></div>
<div id="logoBox" hidden><label for="logo">Logo file (PNG with transparency works best)</label><input id="logo" type="file" accept="image/*"></div>
<div><label for="pos">Position</label><select id="pos"><option value="br">Bottom right</option><option value="bl">Bottom left</option><option value="tr">Top right</option><option value="tl">Top left</option><option value="c">Centre</option><option value="tile">Tiled across the photo</option></select></div>
<div><label for="size">Size</label><select id="size"><option value="0.04">Small</option><option value="0.06" selected>Medium</option><option value="0.09">Large</option></select></div>
<div><label for="op">Opacity</label><select id="op"><option value="0.35">Subtle (35%)</option><option value="0.55" selected>Medium (55%)</option><option value="0.8">Strong (80%)</option></select></div>
<div><label for="col">Text colour</label><select id="col"><option value="#ffffff">White with soft shadow</option><option value="#000000">Black</option></select></div>
<div><label for="fmt">Save as</label><select id="fmt"><option value="image/jpeg|0.92">JPG, high quality</option><option value="image/png|1">PNG</option><option value="image/webp|0.9">WebP</option></select></div>
</div>
<div id="previewWrap" hidden><p class="note">Preview of the first photo:</p><canvas id="preview" style="max-width:100%;border:1px solid var(--line);border-radius:8px"></canvas></div>
<p><button id="run" class="btn" disabled>Watermark photos</button> <button id="zip" class="btn secondary" disabled>Download all as ZIP (Pro)</button></p>
<p id="status" class="note" aria-live="polite"></p>
<div id="grid" class="grid"></div>
</div>
<p class="note">Free: up to 10 photos per batch, downloaded one by one. <a href="/pricing">Pro</a> unlocks unlimited batches and ZIP download on every ShopPhoto Kit tool. Already bought? <a href="/activate">Activate your key</a>.</p>
<h2>Should you watermark marketplace photos?</h2>
<p>A small watermark can discourage copycats from reusing your photos, and a tiled watermark is useful for proofs and previews you send to customers. But marketplace rules differ, so check before you add one to listing photos:</p>
<ul>
<li><strong>Amazon:</strong> the main image must not contain text, logos or watermarks. Extra images have more freedom, but keep them clean.</li>
<li><strong>eBay:</strong> its picture policy doesn't allow borders, text or artwork added to listing photos, so leave watermarks off eBay listings.</li>
<li><strong>Etsy and your own Shopify store:</strong> a subtle watermark is common. Keep it small and away from the product so it doesn't hurt the thumbnail.</li>
</ul>
<h2>Tips for a watermark that protects without distracting</h2>
<ul>
<li>Use a corner position and medium opacity for listing photos; use tiled for previews of digital products and proofs.</li>
<li>Use the same text on every photo, such as your shop name or website.</li>
<li>Resize first, then watermark, so the watermark is the same size on every photo. <a href="/">Resize a batch here</a>.</li>
</ul>
<h2>Official sources</h2>
<ul>
<li><a href="https://sellercentral.amazon.com/gp/help/external/G1881" rel="nofollow">Amazon Seller Central: Product image requirements</a></li>
<li><a href="https://www.ebay.com/help/policies/listing-policies/picture-policy?id=4370" rel="nofollow">eBay: Picture policy</a></li>
</ul>
<script src="https://cdnjs.cloudflare.com/ajax/libs/jszip/3.10.1/jszip.min.js"></script>
<script>
(function(){
var FREE_LIMIT=10;function isPro(){try{return localStorage.getItem('spk_pro')==='1'}catch(e){return false}}
function $(i){return document.getElementById(i)}
var files=[],outputs=[],logoImg=null,drop=$('drop'),input=$('file');
drop.onclick=function(){input.click()};drop.onkeydown=function(e){if(e.key==='Enter'||e.key===' ')input.click()};
drop.ondragover=function(e){e.preventDefault();drop.classList.add('over')};drop.ondragleave=function(){drop.classList.remove('over')};
drop.ondrop=function(e){e.preventDefault();drop.classList.remove('over');add(e.dataTransfer.files)};input.onchange=function(){add(input.files)};
$('kind').onchange=function(){var t=$('kind').value==='text';$('textBox').hidden=!t;$('logoBox').hidden=t;preview()};
['wtext','pos','size','op','col'].forEach(function(id){$(id).addEventListener('input',preview);$(id).addEventListener('change',preview)});
$('logo').onchange=function(){var f=$('logo').files[0];if(!f)return;load(f).then(function(i){logoImg=i;preview()})};
function load(f){return new Promise(function(res,rej){var u=URL.createObjectURL(f),i=new Image();i.onload=function(){res(i);URL.revokeObjectURL(u)};i.onerror=function(){rej(new Error('Could not read '+f.name));URL.revokeObjectURL(u)};i.src=u})}
function add(list){files=[].slice.call(list).filter(function(f){return f.type.indexOf('image/')===0});outputs=[];$('grid').innerHTML='';$('zip').disabled=true;
 var m=files.length+' photo(s) selected.';if([].some.call(list,function(f){return /\.(heic|heif)$/i.test(f.name)||/hei[cf]/i.test(f.type)}))m+=' Have iPhone HEIC photos? Most browsers except Safari can\'t open them: <a href="/heic-to-jpg">convert them to JPG first</a>.';if(!isPro()&&files.length>FREE_LIMIT)m+=' The free version processes the first '+FREE_LIMIT+'. <a href="/pricing">Go Pro</a> for unlimited.';$('status').innerHTML=m;$('run').disabled=!files.length;preview()}
function stamp(ctx,W,H){
 var pos=$('pos').value,k=+$('size').value,op=+$('op').value,base=Math.min(W,H);
 ctx.save();ctx.globalAlpha=op;
 var mw,mh,draw;
 if($('kind').value==='logo'){
  if(!logoImg){ctx.restore();return}
  mh=base*k*1.6;mw=mh*logoImg.width/logoImg.height;if(mw>W*0.6){mw=W*0.6;mh=mw*logoImg.height/logoImg.width}
  draw=function(x,y){ctx.drawImage(logoImg,x,y,mw,mh)};
 }else{
  var t=$('wtext').value.trim();if(!t){ctx.restore();return}
  var fs=Math.max(10,base*k);ctx.font='600 '+fs+'px system-ui,-apple-system,Segoe UI,Roboto,sans-serif';ctx.textBaseline='top';
  mw=ctx.measureText(t).width;mh=fs*1.2;var white=$('col').value==='#ffffff';
  draw=function(x,y){ctx.fillStyle=$('col').value;if(white){ctx.shadowColor='rgba(0,0,0,.45)';ctx.shadowBlur=fs*0.15}ctx.fillText(t,x,y)};
 }
 var m=base*0.03;
 if(pos==='tile'){
  ctx.translate(W/2,H/2);ctx.rotate(-Math.PI/6);var sx=mw+base*0.12,sy=mh+base*0.14,R=Math.hypot(W,H);
  for(var y=-R;y<R;y+=sy)for(var x=-R+((Math.round(y/sy)%2)*sx/2);x<R;x+=sx)draw(x,y);
 }else{
  var x=pos==='c'?(W-mw)/2:(pos.charAt(1)==='l'?m:W-mw-m),y=pos==='c'?(H-mh)/2:(pos.charAt(0)==='t'?m:H-mh-m);draw(x,y);
 }
 ctx.restore();
}
async function render(file,type){var img=await load(file),c=document.createElement('canvas');c.width=img.naturalWidth;c.height=img.naturalHeight;var x=c.getContext('2d');
 if(type==='image/jpeg'){x.fillStyle='#fff';x.fillRect(0,0,c.width,c.height)}x.drawImage(img,0,0);stamp(x,c.width,c.height);return c}
var pv=0;async function preview(){if(!files.length)return;var my=++pv,c=await render(files[0],'image/png');if(my!==pv)return;var p=$('preview'),r=Math.min(1,900/c.width);p.width=c.width*r;p.height=c.height*r;p.getContext('2d').drawImage(c,0,0,p.width,p.height);$('previewWrap').hidden=false}
$('run').onclick=async function(){
 if($('kind').value==='logo'&&!logoImg){$('status').textContent='Choose a logo file first.';return}
 var f=$('fmt').value.split('|'),type=f[0],q=+f[1],ext={'image/jpeg':'jpg','image/png':'png','image/webp':'webp'}[type],batch=isPro()?files:files.slice(0,FREE_LIMIT);
 $('run').disabled=true;outputs=[];$('grid').innerHTML='';var used={},failed=[];
 for(var i=0;i<batch.length;i++){$('status').textContent='Watermarking '+(i+1)+' of '+batch.length+'…';
  try{var c=await render(batch[i],type),b=await new Promise(function(r){c.toBlob(r,type,q)}),name=batch[i].name.replace(/\.[^.]+$/,'')+'-watermarked.'+ext;
   var nm=name,dot=nm.lastIndexOf('.');for(var z=2;used[name];z++)name=nm.slice(0,dot)+'-'+z+nm.slice(dot);used[name]=1;outputs.push({name:name,blob:b});var u=URL.createObjectURL(b),d=document.createElement('div');d.className='thumb';d.innerHTML='<img src="'+u+'" alt=""><a href="'+u+'" download="'+name+'">Download</a><br>'+name;$('grid').appendChild(d)}
  catch(e){failed.push(batch[i].name)}}
 $('status').innerHTML='Done: '+outputs.length+' photo(s) watermarked.'+(isPro()?'':' Download each one below, or <a href="/pricing">go Pro</a> to get them all as one ZIP.');
 if(failed.length)$('status').append(' Skipped, could not open: '+failed.join(', ')+'.');
 $('run').disabled=false;$('zip').disabled=!outputs.length};
$('zip').onclick=async function(){if(!isPro()){location.href='/pricing';return}var z=new JSZip();outputs.forEach(function(o){z.file(o.name,o.blob)});var b=await z.generateAsync({type:'blob'}),a=document.createElement('a');a.href=URL.createObjectURL(b);a.download='shopphoto-kit-watermarked.zip';a.click()};
})();
</script>
"""
guides["watermark-product-photos"]=("Batch Watermark Product Photos Free (Text or Logo)", "Free batch watermark tool for Etsy and Shopify sellers: add your shop name or logo to many product photos at once, in a corner or tiled. Runs in your browser.", "legal", WATERMARK)
WHITEBG = r"""
<h1>Square white background maker for product photos</h1>
<div class="card"><strong>Quick answer:</strong> drop your photos below and each one comes back as a <strong>square (1:1) image on a pure white background</strong>, RGB 255, 255, 255, with empty borders trimmed and the product centred at 85% of the frame. Sizes: 2000 × 2000 for Amazon and Etsy, 2048 for Shopify, 1600 for eBay, 1080 for Instagram. Free for up to 10 photos per batch, with no sign-up and no uploads.</div>
<p class="lead">Turn a batch of product photos into centred, square images on a pure white (RGB 255, 255, 255) background, with the product filling the frame the way Amazon's main image rules expect. Everything runs in your browser; your photos are never uploaded.</p>
<p class="note"><strong>Selling on Etsy?</strong> Most listings also need one unedited photo, and a cleaned-up background doesn't count. <a href="/etsy-unedited-photo">See the rule and check your photos</a>.</p>
<div class="card">
<div id="drop" class="drop" tabindex="0">Drop product photos here or click to choose (JPG, PNG, WebP)</div>
<input id="file" type="file" accept="image/*" multiple hidden>
<div class="controls">
<div><label for="size">Canvas size</label><select id="size"><option value="2000" selected>2000 × 2000 (Amazon, Etsy)</option><option value="2048">2048 × 2048 (Shopify)</option><option value="1600">1600 × 1600 (eBay)</option><option value="1000">1000 × 1000 (smallest with Amazon zoom)</option><option value="1080">1080 × 1080 (Instagram)</option></select></div>
<div><label for="fill">Product fills</label><select id="fill"><option value="0.85" selected>85% of the frame</option><option value="0.9">90%</option><option value="0.8">80%</option><option value="0.95">95%</option></select></div>
<div><label for="trim">Trim empty borders first</label><select id="trim"><option value="1" selected>Yes: crop to the product</option><option value="0">No: keep the whole photo</option></select></div>
<div><label for="clean">Off-white background</label><select id="clean"><option value="12" selected>Turn near-white to pure white</option><option value="24">Stronger (light grey backdrops)</option><option value="0">Leave as is</option></select></div>
<div><label for="bg">Canvas colour</label><select id="bg"><option value="#ffffff" selected>Pure white</option><option value="#f5f5f5">Light grey (#F5F5F5)</option></select></div>
<div><label for="fmt">Save as</label><select id="fmt"><option value="image/jpeg|0.92">JPG, high quality</option><option value="image/png|1">PNG</option><option value="image/webp|0.9">WebP</option></select></div>
</div>
<div id="previewWrap" hidden><p class="note">Preview of the first photo (grey line = canvas edge):</p><canvas id="preview" style="max-width:min(100%,420px);border:1px solid var(--line);border-radius:8px"></canvas><p id="pinfo" class="note"></p></div>
<p><button id="run" class="btn" disabled>Make square white photos</button> <button id="zip" class="btn secondary" disabled>Download all as ZIP (Pro)</button></p>
<p id="status" class="note" aria-live="polite"></p>
<div id="grid" class="grid"></div>
</div>
<p class="note">Free: up to 10 photos per batch, downloaded one by one. <a href="/pricing">Pro</a> unlocks unlimited batches and ZIP download on every ShopPhoto Kit tool. Already bought? <a href="/activate">Activate your key</a>.</p>
<h2>Free or Pro</h2>
<div class="tablewrap"><table>
<tr><th></th><th>Free</th><th>Pro ($19 once)</th></tr>
<tr><td>Square white background, trim, 85% fill</td><td>Yes</td><td>Yes</td></tr>
<tr><td>Photos per batch</td><td>10</td><td>Unlimited</td></tr>
<tr><td>Download</td><td>One by one</td><td>One by one or one ZIP</td></tr>
<tr><td>Same batch sized for Etsy, Amazon, Shopify, eBay and Instagram at once</td><td>10 photos, one by one</td><td>Unlimited, ZIP with a folder per marketplace</td></tr>
<tr><td>Other tools (resize, compress, watermark, rename, HEIC to JPG)</td><td>10 per batch</td><td>Unlimited, ZIP</td></tr>
</table></div>
<p>If you list the same products on more than one marketplace, the <a href="/multi-marketplace-photos">all-marketplaces tool</a> makes every set from one batch, with Amazon's edges forced to pure white. That's where Pro saves the most time. <a href="/pricing">See pricing</a>.</p>
<h2>What this tool does (and doesn't)</h2>
<ul>
<li><strong>Works best with</strong> photos shot on a white or very light backdrop, and PNGs with a transparent background (for example from a background remover). Transparent areas become pure white.</li>
<li><strong>Trims</strong> the empty space around the product, then centres it on a square canvas so it fills the size you choose.</li>
<li><strong>Cleans</strong> off-white backdrop pixels that touch the edge of the photo to pure white, so the background reads as 255, 255, 255. White parts inside the product are left alone unless they touch the edge.</li>
<li><strong>Does not</strong> cut a product out of a coloured or busy background. Remove that background first, save as PNG, then bring it here.</li>
</ul>
<h2>Amazon main image checklist</h2>
<ul>
<li>Pure white background (RGB 255, 255, 255).</li>
<li>The product fills most of the frame. Sellers commonly aim for about 85%, which is this tool's default.</li>
<li>No text, logos, borders or watermarks on the main image.</li>
<li>At least 1,000 px on the longest side so shoppers can zoom; 2000 × 2000 is a safe choice. See the <a href="/amazon-image-requirements">full Amazon image guide</a>.</li>
</ul>
<h2>Tips</h2>
<ul>
<li>Shoot on white paper or a light box with even lighting. The less shadow on the backdrop, the cleaner the result.</li>
<li>If a white product blends into the backdrop, choose <em>Leave as is</em> for the off-white option so its edges aren't touched.</li>
<li>Next steps: <a href="/amazon-white-background-checker">check that the background reads as pure white</a>, <a href="/product-photo-checker">check the batch against marketplace rules</a> or <a href="/compress-photos-for-etsy">compress the files</a>.</li>
</ul>
<h2>Questions</h2>
<p><strong>Does every marketplace want a square photo on white?</strong> No. Amazon's main image needs a pure white background, and square is the usual choice. Etsy shows a square crop in search results but recommends leaving room so the photo also works in landscape and portrait; <a href="/etsy-thumbnail-crop">preview the Etsy crops</a>. eBay's picture policy doesn't allow added borders, so for eBay you may prefer to resize without padding, which the <a href="/multi-marketplace-photos">all-marketplaces tool</a> does.</p>
<p><strong>Will it remove my background?</strong> No. It cleans a white or near-white backdrop to pure white and turns transparent areas white. A coloured or busy background needs a background remover first, or a reshoot on white.</p>
<p><strong>Can I make the background light grey instead?</strong> Yes, choose Light grey (#F5F5F5) as the canvas colour. Keep pure white for Amazon main images.</p>
<p><strong>Is my product cut off?</strong> No. The whole product is scaled to fit inside the square, and the preview shows the first photo before you run the batch.</p>
<p><strong>Can I use it on Etsy's unedited photo?</strong> No. A cleaned-up background means the photo is edited. Keep one straight-from-the-camera photo for that slot; see the <a href="/etsy-unedited-photo">unedited photo rule</a>.</p>
<h2>Official sources</h2>
<ul>
<li><a href="https://sellercentral.amazon.com/gp/help/external/G1881" rel="nofollow">Amazon Seller Central: Product image requirements</a></li>
</ul>
<script src="https://cdnjs.cloudflare.com/ajax/libs/jszip/3.10.1/jszip.min.js"></script>
<script>
(function(){
var FREE_LIMIT=10,MAXSIDE=4000;function isPro(){try{return localStorage.getItem('spk_pro')==='1'}catch(e){return false}}
function $(i){return document.getElementById(i)}
var files=[],outputs=[],drop=$('drop'),input=$('file');
drop.onclick=function(){input.click()};drop.onkeydown=function(e){if(e.key==='Enter'||e.key===' ')input.click()};
drop.ondragover=function(e){e.preventDefault();drop.classList.add('over')};drop.ondragleave=function(){drop.classList.remove('over')};
drop.ondrop=function(e){e.preventDefault();drop.classList.remove('over');add(e.dataTransfer.files)};input.onchange=function(){add(input.files)};
['size','fill','trim','clean','bg'].forEach(function(id){$(id).addEventListener('change',preview)});
function load(f){return new Promise(function(res,rej){var u=URL.createObjectURL(f),i=new Image();i.onload=function(){res(i);URL.revokeObjectURL(u)};i.onerror=function(){rej(new Error('Could not read '+f.name));URL.revokeObjectURL(u)};i.src=u})}
function add(list){files=[].slice.call(list).filter(function(f){return f.type.indexOf('image/')===0});outputs=[];$('grid').innerHTML='';$('zip').disabled=true;
 var m=files.length+' photo(s) selected.';if([].some.call(list,function(f){return /\.(heic|heif)$/i.test(f.name)||/hei[cf]/i.test(f.type)}))m+=' Have iPhone HEIC photos? Most browsers except Safari can\'t open them: <a href="/heic-to-jpg">convert them to JPG first</a>.';if(!isPro()&&files.length>FREE_LIMIT)m+=' The free version processes the first '+FREE_LIMIT+'. <a href="/pricing">Go Pro</a> for unlimited.';$('status').innerHTML=m;$('run').disabled=!files.length;preview()}
async function render(file){
 var img=await load(file),w=img.naturalWidth,h=img.naturalHeight,r=Math.min(1,MAXSIDE/Math.max(w,h));w=Math.max(1,Math.round(w*r));h=Math.max(1,Math.round(h*r));
 var c=document.createElement('canvas');c.width=w;c.height=h;var x=c.getContext('2d');x.fillStyle='#fff';x.fillRect(0,0,w,h);x.drawImage(img,0,0,w,h);
 var id=x.getImageData(0,0,w,h),d=id.data,tol=+$('clean').value,lim=255-Math.max(tol,8),n=w*h;
 function light(p){var k=p*4;return d[k]>=lim&&d[k+1]>=lim&&d[k+2]>=lim}
 if(tol>0){var seen=new Uint8Array(n),st=new Int32Array(n),sp=0,p,i;
  function push(q){if(!seen[q]&&light(q)){seen[q]=1;st[sp++]=q}}
  for(i=0;i<w;i++){push(i);push((h-1)*w+i)}for(i=0;i<h;i++){push(i*w);push(i*w+w-1)}
  while(sp){p=st[--sp];var k=p*4;d[k]=d[k+1]=d[k+2]=255;var px=p%w;if(px>0)push(p-1);if(px<w-1)push(p+1);if(p>=w)push(p-w);if(p<n-w)push(p+w)}
  x.putImageData(id,0,0)}
 var bx=0,by=0,bw=w,bh=h;
 if($('trim').value==='1'){var x0=w,y0=h,x1=-1,y1=-1;for(var yy=0;yy<h;yy++)for(var xx=0;xx<w;xx++){if(!light(yy*w+xx)){if(xx<x0)x0=xx;if(xx>x1)x1=xx;if(yy<y0)y0=yy;if(yy>y1)y1=yy}}
  if(x1>=0){bx=x0;by=y0;bw=x1-x0+1;bh=y1-y0+1}}
 var S=+$('size').value,f=+$('fill').value,sc=S*f/Math.max(bw,bh);if($('trim').value!=='1')sc=Math.min(sc,S/Math.max(bw,bh));
 var dw=Math.round(bw*sc),dh=Math.round(bh*sc),o=document.createElement('canvas');o.width=o.height=S;var ox=o.getContext('2d');
 ox.fillStyle=$('bg').value;ox.fillRect(0,0,S,S);ox.imageSmoothingQuality='high';ox.drawImage(c,bx,by,bw,bh,Math.round((S-dw)/2),Math.round((S-dh)/2),dw,dh);
 return {c:o,fill:Math.round(Math.max(dw,dh)/S*100),up:sc>2}}
var pv=0;async function preview(){if(!files.length)return;var my=++pv;try{var R=await render(files[0])}catch(e){$('status').textContent=e.message+'. ';if(/\.(heic|heif)$/i.test(files[0].name))$('status').insertAdjacentHTML('beforeend','Most browsers except Safari can\'t open HEIC: <a href="/heic-to-jpg">convert it to JPG first</a>.');return}if(my!==pv)return;
 var p=$('preview'),k=Math.min(1,420/R.c.width);p.width=R.c.width*k;p.height=R.c.height*k;p.getContext('2d').drawImage(R.c,0,0,p.width,p.height);
 $('pinfo').textContent='Product spans '+R.fill+'% of the canvas on its longest side.'+(R.up?' The product was enlarged a lot to fill the frame; start from a larger photo if it looks soft.':'');$('previewWrap').hidden=false}
$('run').onclick=async function(){
 var f=$('fmt').value.split('|'),type=f[0],q=+f[1],ext={'image/jpeg':'jpg','image/png':'png','image/webp':'webp'}[type],batch=isPro()?files:files.slice(0,FREE_LIMIT);
 $('run').disabled=true;outputs=[];$('grid').innerHTML='';var used={},failed=[];
 for(var i=0;i<batch.length;i++){$('status').textContent='Processing '+(i+1)+' of '+batch.length+'…';
  try{var R=await render(batch[i]),b=await new Promise(function(r){R.c.toBlob(r,type,q)}),name=batch[i].name.replace(/\.[^.]+$/,'')+'-white-'+R.c.width+'.'+ext;
   var nm=name,dot=nm.lastIndexOf('.');for(var z=2;used[name];z++)name=nm.slice(0,dot)+'-'+z+nm.slice(dot);used[name]=1;outputs.push({name:name,blob:b});var u=URL.createObjectURL(b),d=document.createElement('div');d.className='thumb';d.innerHTML='<img src="'+u+'" alt=""><a href="'+u+'" download="'+name+'">Download</a><br>'+name;$('grid').appendChild(d)}
  catch(e){failed.push(batch[i].name)}}
 $('status').innerHTML='Done: '+outputs.length+' photo(s) on a square white background.'+(isPro()?'':' Download each one below, or <a href="/pricing">go Pro</a> to get them all as one ZIP.');
 if(failed.length)$('status').append(' Skipped, could not open: '+failed.join(', ')+'.');
 $('run').disabled=false;$('zip').disabled=!outputs.length};
$('zip').onclick=async function(){if(!isPro()){location.href='/pricing';return}var z=new JSZip();outputs.forEach(function(o){z.file(o.name,o.blob)});var b=await z.generateAsync({type:'blob'}),a=document.createElement('a');a.href=URL.createObjectURL(b);a.download='shopphoto-kit-white-background.zip';a.click()};
})();
</script>
"""
guides["square-white-background"]=("Square White Background for Product Photos: Free Batch Maker", "Put product photos on a square pure white (255, 255, 255) background in one batch: trims borders, centres the product at 85%, sizes for Amazon, Etsy, Shopify, eBay and Instagram. Free, runs in your browser.", "legal", WHITEBG)
TITLES = r"""
<h1>Title character limit checker: Amazon, eBay, Etsy (2026)</h1>
<div class="card"><strong>Quick answer:</strong> title character limits in 2026 are <strong>Amazon 75</strong> (most categories, since July 27, 2026), <strong>eBay 80</strong>, <strong>Etsy 140</strong>, <strong>Google Shopping 150</strong> and <strong>Shopify 255</strong>. Spaces and punctuation count on all of them.</div>
<p class="lead">Paste one title, or a whole list with one title per line, and see at once whether each fits Etsy, eBay, Amazon, Google Shopping and Shopify. It also flags characters Amazon rejects, invisible characters from copy and paste, repeated words and stray spaces. Nothing you type leaves your browser.</p>
<div class="card">
<label for="titles">Titles (one per line)</label>
<textarea id="titles" rows="6" style="width:100%;padding:10px;border:1px solid var(--line);border-radius:8px;font:inherit" placeholder="Personalized Leather Dog Collar, Engraved Brass Name Plate, Handmade Gift for Dog Lovers">Personalized Leather Dog Collar, Engraved Brass Name Plate, Handmade Gift for Dog Lovers</textarea>
<p class="note" id="sum"></p>
<div class="tablewrap"><table id="res"></table></div>
<p><button id="csv" class="btn secondary" type="button">Download results as CSV</button></p>
</div>
<p>Have a whole catalog on Amazon? <a href="/amazon-title-bulk-checker">Check every title in your Seller Central report at once</a>.</p>
<h2>Title limits by marketplace</h2>
<div class="tablewrap"><table>
<tr><th>Marketplace</th><th>Limit</th><th>What to know</th></tr>
<tr><td>Amazon</td><td>75 characters</td><td>Since July 27, 2026, titles in all non-media categories are limited to 75 characters including spaces, down from 200. Extra details go in the new Item Highlights field (125 characters). Titles that break the rules may be rewritten by Amazon or suppressed from search. Avoid special characters such as ~ ! * $ ? _ { } # &lt; &gt; | ; ^ and emoji. <a href="/amazon-title-75-characters">How to rewrite titles for the 75-character limit</a>.</td></tr>
<tr><td>eBay</td><td>80 characters</td><td>Spaces count. eBay recommends using as much of the 80 as you can, with brand, model, colour and size. <a href="/ebay-title-generator#too-long">Refused under 80? Check for invisible characters</a>.</td></tr>
<tr><td>Etsy</td><td>140 characters</td><td>Spaces and punctuation count. Search results and phones show only the start, so put the most important words in the first 40 or so characters.</td></tr>
<tr><td>Google Shopping</td><td>150 characters</td><td>Merchant Center product titles can be up to 150 characters. Google says shoppers usually notice only the first 70 characters or fewer, depending on screen size.</td></tr>
<tr><td>Shopify</td><td>255 characters</td><td>The product title field allows 255 characters, but Google usually shows only about 60 characters of your page title in search results.</td></tr>
</table></div>
<h2>Writing one title that works everywhere</h2>
<ol>
<li>Write the Amazon version first: brand, product type and the one or two details that matter most, in 75 characters.</li>
<li>Extend it for eBay to about 80 characters with model, size or colour. The <a href="/ebay-title-generator">eBay title generator</a> fills the 80 characters in eBay's suggested order.</li>
<li>Extend it again for Etsy with the materials, style or occasion buyers search for, keeping the core words at the start.</li>
<li>Say each word once. Repeating keywords doesn't help on any of these marketplaces, and Amazon may flag it.</li>
</ol>
<h2>Common questions</h2>
<h3>Do spaces count toward the limit?</h3>
<p>Yes. Amazon, eBay, Etsy, Google and Shopify all count spaces and punctuation as characters. This checker counts the same way.</p>
<h3>eBay says my title is too long, but it's under 80. Why?</h3>
<p>Text copied from a website, a spreadsheet or another listing can carry invisible characters, such as zero-width spaces, that still count. The checker above lists them in the Notes column. The <a href="/ebay-title-generator#too-long">eBay title generator</a> can remove them in one click.</p>
<h3>What happens to an Amazon title over 75 characters?</h3>
<p>Amazon may suggest a shorter, rewritten title or suppress the listing from search. Move the extra details into Item Highlights (125 characters). See <a href="/amazon-title-75-characters">how to rewrite titles for the 75-character limit</a>.</p>
<h3>Is a longer Etsy title better?</h3>
<p>Not necessarily. Etsy allows 140 characters but its Seller Handbook recommends clear titles of fewer than 15 words, with the item named first. The <a href="/etsy-title-generator">Etsy title generator</a> builds one in that order.</p>
<h2>Selling the same item on several marketplaces?</h2>
<p>Photos have different rules too: Etsy suggests 2000 px wide, Amazon needs a pure white main image, eBay doesn't allow borders. The <a href="/multi-marketplace-photos">all-marketplaces photo tool</a> makes a correctly sized set for Etsy, Amazon, Shopify, eBay and Instagram from one batch of photos, in your browser. Or <a href="/marketplace-image-sizes">see every marketplace's photo size</a> and <a href="/">resize a batch for free</a>.</p>
<h2>Sources</h2>
<ul>
<li><a href="https://sellercentral.amazon.com/gp/help/external/GYTR6SYGFA5E3EQC" rel="nofollow">Amazon Seller Central: Product title requirements and guidelines</a></li>
<li><a href="https://www.ebay.com/sellercenter/listings/create-listings" rel="nofollow">eBay Seller Center: Create great listings</a></li>
<li><a href="https://developer.ebay.com/api-docs/user-guides/static/trading-user-guide/listing-title.html" rel="nofollow">eBay developer docs: listing title (80 characters)</a></li>
<li><a href="https://developers.etsy.com/documentation/reference/#operation/createDraftListing" rel="nofollow">Etsy Open API: createDraftListing (title up to 140 characters)</a></li>
<li><a href="https://www.etsy.com/seller-handbook/article/1347574487014" rel="nofollow">Etsy Seller Handbook: The anatomy of a well-crafted Etsy listing</a></li>
<li><a href="https://support.google.com/merchants/answer/6324415?hl=en" rel="nofollow">Google Merchant Center Help: Title [title] (1–150 characters)</a></li>
<li><a href="https://matrixify.app/documentation/shopify-limits/" rel="nofollow">Matrixify: Shopify limits (product title up to 255 characters)</a></li>
</ul>
<p class="note">Limits last checked December 2026. Marketplaces change these rules, and some categories have stricter limits, so check your category before a bulk edit.</p>
<script>
(function(){
var L=[['Amazon',75],['eBay',80],['Etsy',140],['Google Shopping',150],['Shopify',255]];
var HID=/[\u00AD\u034F\u061C\u180E\u200B-\u200F\u2028-\u202E\u2060-\u2064\uFEFF]/g,bad=/[~!*$?_{}#<>|;^¬¦]/g, emoji=/[\u{1F300}-\u{1FAFF}\u{2600}-\u{27BF}]/u, stop={a:1,an:1,and:1,the:1,for:1,of:1,with:1,in:1,to:1,on:1,by:1,or:1,'&':1};
function len(t){return [...t].length}
function issues(t){var o=[],hid=(t.match(HID)||[]).length;if(hid)o.push(hid+' invisible character'+(hid>1?'s':'')+' (counted; '+([...t].length-hid)+' without)');if(/^\s|\s$/.test(t))o.push('leading/trailing space');if(/\s{2,}/.test(t))o.push('double space');
 var b=t.match(bad);if(b)o.push('Amazon disallows: '+[...new Set(b)].join(' '));if(emoji.test(t))o.push('emoji');
 var c={};t.toLowerCase().split(/[^a-z0-9']+/).forEach(function(w){if(w&&!stop[w])c[w]=(c[w]||0)+1});var r=Object.keys(c).filter(function(w){return c[w]>2});if(r.length)o.push('repeated: '+r.join(', '));
 var caps=t.split(/\s+/).filter(function(w){return w.length>3&&w===w.toUpperCase()&&/[A-Z]/.test(w)});if(caps.length>2)o.push('many ALL-CAPS words');return o}
function esc(x){return x.replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
var rows=[];
function run(){
 var lines=document.getElementById('titles').value.split('\n').filter(function(l){return l.trim()});
 rows=lines.map(function(t){var n=len(t);return{t:t,n:n,fit:L.map(function(x){return n<=x[1]}),iss:issues(t)}});
 var h='<tr><th>Title</th><th>Chars</th>'+L.map(function(x){return '<th>'+x[0]+' ('+x[1]+')</th>'}).join('')+'<th>Notes</th></tr>';
 rows.forEach(function(r){h+='<tr><td>'+esc(r.t)+'</td><td>'+r.n+'</td>'+r.fit.map(function(f,i){return '<td style="color:'+(f?'var(--accent)':'#b42318')+'">'+(f?'✓ fits':'✗ '+(r.n-L[i][1])+' over')+'</td>'}).join('')+'<td>'+(r.iss.length?esc(r.iss.join('; ')):'–')+'</td></tr>'});
 document.getElementById('res').innerHTML=h;
 var amz=rows.filter(function(r){return r.n>75}).length;
 document.getElementById('sum').textContent=rows.length?rows.length+' title(s) checked. '+(amz?amz+' too long for Amazon’s 75-character limit.':'All fit Amazon’s 75-character limit.'):'';
}
document.getElementById('titles').addEventListener('input',run);run();
document.getElementById('csv').onclick=function(){var q=function(v){return '"'+String(v).replace(/"/g,'""')+'"'};
 var out=[['Title','Characters'].concat(L.map(function(x){return x[0]+' ('+x[1]+')'})).concat(['Notes']).map(q).join(',')];
 rows.forEach(function(r){out.push([r.t,r.n].concat(r.fit.map(function(f){return f?'fits':'too long'})).concat([r.iss.join('; ')]).map(q).join(','))});
 var a=document.createElement('a');a.href=URL.createObjectURL(new Blob(['\ufeff'+out.join('\r\n')],{type:'text/csv'}));a.download='title-check.csv';a.click()};
})();
</script>
"""
guides["listing-title-checker"]=("Title Character Limits 2026: Amazon 75, eBay 80, Etsy 140 (Checker)", "Title character limits in one place: Amazon 75 (since July 2026), eBay 80, Etsy 140, Google Shopping 150, Shopify 255. Paste titles to check them all at once, invisible characters included.", "legal", TITLES)
TAGS = r"""
<h1>Etsy tag checker</h1>
<p class="lead">Paste your Etsy tags, separated by commas or one per line. See at once which ones are too long, use characters Etsy rejects, or repeat each other, and copy a clean set of 13 back into your listing. Nothing you type leaves your browser.</p>
<div class="card">
<label for="tags">Your tags</label>
<textarea id="tags" rows="5" style="width:100%;padding:10px;border:1px solid var(--line);border-radius:8px;font:inherit">personalized dog collar, leather dog collar, engraved name plate, dog lover gift, custom pet collar, handmade collar, brass name tag, dog collar with name, puppy collar, gift for dog owner, dog</textarea>
<p class="note" id="sum"></p>
<div class="tablewrap"><table id="res"></table></div>
<p><button id="copy" class="btn" type="button">Copy valid tags</button> <span class="note" id="copied"></span></p>
</div>
<h2>Etsy's tag rules</h2>
<ul>
<li>Up to <strong>13 tags</strong> per listing.</li>
<li>Each tag can be up to <strong>20 characters</strong>, spaces included.</li>
<li>Only letters, numbers and spaces. An apostrophe (') or hyphen (-) is allowed inside a word, but a tag can't start with one. Accented letters such as é and ü are allowed.</li>
</ul>
<h2>How to get more out of your 13 tags</h2>
<ul>
<li><strong>Use all 13.</strong> Every empty slot is a search you can't be matched to.</li>
<li><strong>Use phrases, not single words.</strong> Etsy recommends multi-word phrases: "leather dog collar" can match more specific searches than "collar".</li>
<li><strong>Make each tag different.</strong> Thirteen variations of the same phrase add little. Cover the item, material, style, occasion and who it's for.</li>
<li><strong>Match your title.</strong> Put your two or three strongest phrases in both your title and your tags. <a href="/etsy-title-generator">Build and check your Etsy title here</a>.</li>
</ul>
<p>Good tags bring shoppers to your listing; good photos make them click. <a href="/etsy-thumbnail-crop">Preview your Etsy thumbnail</a> or <a href="/?preset=etsy">resize a batch for Etsy</a>.</p>
<h2>Official sources</h2>
<ul>
<li><a href="https://help.etsy.com/hc/articles/360000336307" rel="nofollow">Etsy Help: How to use tags to get found in search</a></li>
<li><a href="https://www.etsy.com/seller-handbook/article/keywords-101-everything-you-need-to-know/382774281517" rel="nofollow">Etsy Seller Handbook: Keywords 101</a></li>
</ul>
<p class="note">Rules last checked December 2026.</p>
<script>
(function(){
var ok=/^[A-Za-z0-9À-ÖØ-öø-ÿŒœ][A-Za-z0-9À-ÖØ-öø-ÿŒœ '’\-]*$/;
function esc(x){return x.replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
var valid=[];
function run(){
 var raw=document.getElementById('tags').value.split(/[,\n]+/).map(function(t){return t.trim().replace(/\s+/g,' ')}).filter(Boolean);
 var seen={},h='<tr><th>#</th><th>Tag</th><th>Chars</th><th>Status</th></tr>';valid=[];
 raw.forEach(function(t,i){var n=[...t].length,low=t.toLowerCase(),st=[];
  if(n>20)st.push('too long by '+(n-20));
  if(!ok.test(t))st.push(/^['’\-]/.test(t)?"can't start with ' or -":'has characters Etsy rejects');
  if(seen[low])st.push('duplicate of #'+seen[low]);
  var good=!st.length;if(good&&valid.length>=13)st.push('over the 13-tag limit');
  if(!st.length){valid.push(t);seen[low]=i+1;if(t.indexOf(' ')<0)st.push('ok · single word, a phrase may match more searches')}
  else if(!seen[low])seen[low]=i+1;
  var isOk=!st.length||/^ok/.test(st[0]);
  h+='<tr><td>'+(i+1)+'</td><td>'+esc(t)+'</td><td>'+n+'/20</td><td style="color:'+(isOk?'var(--accent)':'#b42318')+'">'+(st.length?esc(st.join('; ')):'✓ ok')+'</td></tr>'});
 document.getElementById('res').innerHTML=raw.length?h:'';
 var left=13-valid.length;
 document.getElementById('sum').textContent=raw.length?valid.length+' of 13 tag slots filled with valid tags.'+(left>0?' You have '+left+' slot'+(left>1?'s':'')+' left.':''):'';
}
try{var q=new URLSearchParams(location.search).get('tags');if(q)document.getElementById('tags').value=q}catch(e){}
document.getElementById('tags').addEventListener('input',run);run();
document.getElementById('copy').onclick=function(){var t=valid.join(', ');function done(){document.getElementById('copied').textContent='Copied '+valid.length+' tag(s).'}
 if(navigator.clipboard)navigator.clipboard.writeText(t).then(done,function(){prompt('Copy your tags:',t)});else prompt('Copy your tags:',t)};
})();
</script>
"""
guides["etsy-tag-checker"]=("Etsy Tag Checker: 13 Tags, 20 Characters, Allowed Characters", "Free Etsy tag checker: paste your tags to find ones over 20 characters, characters Etsy rejects, duplicates and empty slots, then copy a clean set of 13.", "legal", TAGS)
AMZT = f"""
<h1>Amazon's 75-character title limit: how to rewrite your titles</h1>
<div class="card"><strong>Quick answer:</strong> since <strong>July 27, 2026</strong>, Amazon product titles in all non-media categories must be <strong>75 characters or fewer, including spaces</strong>, down from 200 in most categories. Details that no longer fit go in a new <strong>Item Highlights</strong> field of up to <strong>125 characters</strong>, which is also searchable. <a href="/listing-title-checker">Check your titles now</a>.</div>
{CHECKED}
<h2>What changed</h2>
<div class="tablewrap"><table>
<tr><th></th><th>Before</th><th>Since July 27, 2026</th></tr>
<tr><td>Title length</td><td>Up to 200 characters in most categories (125 in some apparel)</td><td>Up to 75 characters, including spaces</td></tr>
<tr><td>Where extra details go</td><td>Crammed into the title</td><td>Item Highlights, up to 125 characters</td></tr>
<tr><td>Which products</td><td colspan="2">All product types except media (books, music, video and DVD)</td></tr>
<tr><td>What Amazon does with long titles</td><td colspan="2">Amazon suggests AI-written replacements. Sellers can review them under Manage All Inventory, then Edit, then View enhancements. Brand owners get a review period before changes are applied.</td></tr>
</table></div>
<p>Amazon's reason is mobile shopping: phones show only the first part of a title, so a short, clear title is more likely to be read in full. Amazon has said Item Highlights are a search input like the title, so moving words there should not cost you search visibility.</p>
<h2>What stays in the title, and what moves</h2>
<div class="tablewrap"><table>
<tr><th>Keep in the title (75)</th><th>Move to Item Highlights (125)</th></tr>
<tr><td>Brand</td><td>Materials</td></tr>
<tr><td>Product type</td><td>Secondary features</td></tr>
<tr><td>The one attribute that sets it apart</td><td>Recommended uses and occasions</td></tr>
<tr><td>Colour, size or pack count that defines the variation</td><td>Compatibility details</td></tr>
<tr><td>Model number if buyers search for it</td><td>Other supporting attributes</td></tr>
</table></div>
<p>Leave out of both: promotional phrases such as "best seller" or "free shipping", subjective claims, decorative symbols and repeated keywords. Write highlights as short comma-separated phrases, not sentences.</p>
<h2>Three rewrites</h2>
<p><strong>Kitchen</strong><br>
Before (128): <em>Acme Stainless Steel Insulated Water Bottle 32 oz, Leak Proof Lid, Keeps Drinks Cold 24 Hours, Hot 12 Hours, BPA Free, Navy Blue</em><br>
Title (45): <code>Acme Insulated Water Bottle, 32 oz, Navy Blue</code><br>
Highlights: <code>Stainless steel, leak-proof lid, cold 24 hours, hot 12 hours, BPA-free</code></p>
<p><strong>Handmade</strong><br>
Before (99): <em>Personalized Leather Dog Collar with Engraved Brass Name Plate, Handmade Gift for Dog Lovers, Brown</em><br>
Title (53): <code>Oakpaw Personalized Leather Dog Collar, Brown, Medium</code><br>
Highlights: <code>Engraved brass name plate, full-grain leather, handmade, gift for dog lovers</code></p>
<p><strong>Electronics</strong><br>
Before (118): <em>Voltix 65W USB C Charger, GaN Fast Charging Wall Plug with 3 Ports for MacBook, iPhone 16, Samsung Galaxy, iPad, White</em><br>
Title (43): <code>Voltix 65W USB-C GaN Charger, 3-Port, White</code><br>
Highlights: <code>Fast charging, foldable plug, works with MacBook, iPhone, Samsung Galaxy, iPad</code></p>
<p class="note">Brands in these examples are made up. Paste your own titles into the <a href="/listing-title-checker">title length checker</a> to see which ones are over 75, and which use characters Amazon rejects, such as ! * $ ? _ {{ }} # and emoji.</p>
<h2>A quick process for a whole catalogue</h2>
<ol>
<li>Export your listings and paste all the titles into the <a href="/listing-title-checker">checker</a>, one per line. Download the CSV.</li>
<li>Sort by length and start with the longest titles. They are the most likely to be rewritten by Amazon.</li>
<li>For each, write brand + product type + key attribute + variation in 75 characters, then move the rest to Item Highlights.</li>
<li>Review Amazon's suggested titles under View enhancements before accepting them, so the AI doesn't drop something that matters.</li>
<li>Check your other channels too: eBay allows 80 characters and Etsy 140, so a 75-character Amazon title is a good core for all three.</li>
</ol>
<p>Hundreds of titles to redo, or other marketplaces and languages to keep in step? Join the free <a href="/catalog-rewrite">catalog rewrite pilot</a>.</p>
<p>While you're updating listings, make sure the photos meet the rules as well: <a href="/amazon-image-requirements">Amazon image requirements</a>, or <a href="/?preset=amazon">resize a batch for Amazon</a>.</p>
<h2>Sources</h2>
<ul>
<li><a href="https://sellercentral.amazon.com/gp/help/external/GYTR6SYGFA5E3EQC" rel="nofollow">Amazon Seller Central: Product title requirements and guidelines</a></li>
<li><a href="https://sellercentral.amazon.com/seller-forums/discussions/t/145b6d0f-999c-4555-896c-c694bda2e470" rel="nofollow">Amazon Seller Forums: Updates to improve your product titles begin on July 27</a></li>
</ul>
"""
guides["amazon-title-75-characters"]=("Amazon 75-Character Title Limit (2026): How to Rewrite Your Titles", "Amazon now limits product titles to 75 characters. What changed on July 27, 2026, what to keep in the title, what moves to Item Highlights, and three rewrites.", "legal", AMZT)
CHECKER = r"""
<h1>Product photo checker</h1>
<p class="lead">Drop in a batch of listing photos and check every one against Etsy, Amazon, eBay and Shopify image rules in seconds: pixel size, shape and file size. Photos stay on your device.</p>
<p class="note"><strong>New Etsy rule:</strong> most listings need one unedited photo of the real item. Resizing, cropping and watermarks are allowed without AI. <a href="/etsy-unedited-photo">Check your photos</a>.</p>
<div class="card">
<div id="drop" class="drop" tabindex="0">Drop product photos here or click to choose (any number)</div>
<input id="file" type="file" accept="image/*" multiple hidden>
<div class="controls"><div><label for="mk">Check against</label><select id="mk"><option value="etsy">Etsy</option><option value="amazon">Amazon</option><option value="ebay">eBay</option><option value="shopify">Shopify</option></select></div></div>
<p id="sum" class="note" aria-live="polite"></p>
<div class="tablewrap"><table id="res"></table></div>
<p id="fix" hidden></p>
</div>
<h2>What each marketplace checks</h2>
<div class="tablewrap"><table>
<tr><th>Marketplace</th><th>Checked here</th></tr>
<tr><td><a href="/etsy-image-size">Etsy</a></td><td>At least 2,000 px on both sides recommended; under 635 px may rank lower; files over 1 MB may fail to upload on slow connections; first photo landscape or square</td></tr>
<tr><td><a href="/amazon-image-requirements">Amazon</a></td><td>500 px minimum on the longest side; over 1,000 px enables zoom; 10,000 px maximum</td></tr>
<tr><td><a href="/ebay-photo-size">eBay</a></td><td>500 px minimum on the longest side; about 1,600 px recommended; 12 MB maximum</td></tr>
<tr><td><a href="/shopify-image-size">Shopify</a></td><td>5,000 × 5,000 px (25 MP) and 20 MB maximum; mixed shapes make product grids uneven</td></tr>
</table></div>
<p class="note">This checker looks at size, shape and file size only. For Amazon's pure white main-image background, use the <a href="/amazon-white-background-checker">white background checker</a>; other content rules are for you to review. Rules last checked December 2026; see each guide for official sources.</p>
<h2>Fixing what it finds</h2>
<ul>
<li><strong>Too small or the wrong shape:</strong> <a href="/">resize the batch</a> with a marketplace preset. Use <em>Fit</em> to keep the whole product.</li>
<li><strong>File too large:</strong> <a href="/compress-photos-for-etsy">compress the batch</a> under 1 MB or any target.</li>
<li><strong>Mixed shapes in one listing:</strong> resize everything to one preset so your gallery looks consistent.</li>
</ul>
<script>
(function(){
function $(i){return document.getElementById(i)}
var R={
 etsy:function(w,h,b){var o=[],m=Math.min(w,h);if(m<635)o.push(['bad','Under 635 px: may rank lower in search']);else if(m<2000)o.push(['warn','Under 2,000 px: Etsy recommends at least 2,000 on both sides']);if(b>1e6)o.push(['warn','Over 1 MB: may not finish uploading on slow connections']);if(h>w)o.push(['warn','Portrait: avoid as the first photo']);return o},
 amazon:function(w,h,b){var o=[],M=Math.max(w,h);if(M<500)o.push(['bad','Under 500 px on the longest side: Amazon rejects it']);else if(M<=1000)o.push(['warn','1,000 px or less: shoppers can\'t zoom']);if(M>10000)o.push(['bad','Over 10,000 px: too large']);return o},
 ebay:function(w,h,b){var o=[],M=Math.max(w,h);if(M<500)o.push(['bad','Under 500 px on the longest side: below eBay\'s minimum']);else if(M<1600)o.push(['warn','Under 1,600 px: eBay recommends about 1,600']);if(b>12e6)o.push(['bad','Over 12 MB: too large for eBay']);return o},
 shopify:function(w,h,b){var o=[];if(w>5000||h>5000||w*h>25e6)o.push(['bad','Over 5,000 × 5,000 px (25 MP): too large']);if(b>20e6)o.push(['bad','Over 20 MB: too large']);if(Math.max(w,h)<800)o.push(['warn','Under 800 px: looks soft when zoomed']);return o}
};
var items=[],drop=$('drop'),input=$('file');
drop.onclick=function(){input.click()};drop.onkeydown=function(e){if(e.key==='Enter'||e.key===' ')input.click()};
drop.ondragover=function(e){e.preventDefault();drop.classList.add('over')};drop.ondragleave=function(){drop.classList.remove('over')};
drop.ondrop=function(e){e.preventDefault();drop.classList.remove('over');add(e.dataTransfer.files)};input.onchange=function(){add(input.files)};$('mk').onchange=show;
function dims(f){return new Promise(function(res){var u=URL.createObjectURL(f),i=new Image();i.onload=function(){res({w:i.naturalWidth,h:i.naturalHeight});URL.revokeObjectURL(u)};i.onerror=function(){res(null);URL.revokeObjectURL(u)};i.src=u})}
async function add(list){var fs=[].slice.call(list).filter(function(f){return f.type.indexOf('image/')===0});items=[];$('sum').textContent='Reading '+fs.length+' photo(s)…';
 for(var i=0;i<fs.length;i++){var d=await dims(fs[i]);items.push({n:fs[i].name,b:fs[i].size,d:d})}show()}
function kb(n){return n>=1e6?(n/1e6).toFixed(1)+' MB':Math.round(n/1e3)+' KB'}
function ratio(w,h){var r=w/h;return Math.abs(r-1)<.02?'square':Math.abs(r-4/3)<.02?'4:3':Math.abs(r-3/4)<.02?'3:4':r>1?'landscape':'portrait'}
function esc(x){return x.replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
function show(){if(!items.length)return;var mk=$('mk').value,bad=0,warn=0,shapes={},size=false,big=false;
 var h='<tr><th>Photo</th><th>Pixels</th><th>Shape</th><th>File</th><th>Result</th></tr>';
 items.forEach(function(it){if(!it.d){h+='<tr><td>'+esc(it.n)+'</td><td colspan="4">Could not read this file</td></tr>';bad++;return}
  var o=R[mk](it.d.w,it.d.h,it.b),sh=ratio(it.d.w,it.d.h);shapes[sh]=1;
  var worst=o.some(function(x){return x[0]==='bad'})?'bad':o.length?'warn':'ok';if(worst==='bad')bad++;else if(worst==='warn')warn++;
  o.forEach(function(x){if(/MB/.test(x[1]))big=true;else size=true});
  h+='<tr><td>'+esc(it.n)+'</td><td>'+it.d.w+' × '+it.d.h+'</td><td>'+sh+'</td><td>'+kb(it.b)+'</td><td style="color:'+(worst==='ok'?'var(--accent)':worst==='warn'?'var(--warn)':'#b42318')+'">'+(o.length?o.map(function(x){return esc(x[1])}).join('<br>'):'✓ Meets the rules')+'</td></tr>'});
 $('res').innerHTML=h;var mixed=Object.keys(shapes).length>1;
 $('sum').textContent=items.length+' photo(s) checked for '+$('mk').options[$('mk').selectedIndex].text+': '+(items.length-bad-warn)+' fine, '+warn+' with warnings, '+bad+' failing.'+(mixed?' Your photos have mixed shapes ('+Object.keys(shapes).join(', ')+').':'');
 var f=[];if(size||mixed)f.push('<a class="btn" href="/?preset='+mk+'">Resize all for '+$('mk').options[$('mk').selectedIndex].text+'</a>');if(big)f.push('<a class="btn secondary" href="/compress-photos-for-etsy">Compress the large ones</a>');
 $('fix').innerHTML=f.join(' ');$('fix').hidden=!f.length}
})();
</script>
"""
guides["product-photo-checker"]=("Product Photo Checker for Etsy, Amazon, eBay and Shopify", "Free batch checker: drop in your listing photos and see which ones are too small, too large or the wrong shape for Etsy, Amazon, eBay or Shopify.", "legal", CHECKER)
EBAYFEE = r"""
<h1>eBay fee calculator</h1>
<p class="lead">See what eBay.com takes from a sale, what you keep, and the lowest price that still breaks even. It includes the sales tax that eBay counts in its fee and the price steps in handbags, jewelry, watches and sneakers. Nothing you type leaves your browser.</p>
<div class="card">
<div class="controls">
<div><label for="cat">Category</label><select id="cat">
<option value="most">Most categories (13.6%)</option>
<option value="media">Books, movies, TV, music except vinyl (15.3%)</option>
<option value="coll">Coins, comics, trading cards (13.25%)</option>
<option value="bull">Bullion</option>
<option value="bags">Women's bags &amp; handbags</option>
<option value="jewel">Jewelry (not watches)</option>
<option value="watch">Watches, parts &amp; accessories</option>
<option value="shoes">Athletic shoes, men's and women's</option>
<option value="guitar">Guitars &amp; basses</option>
<option value="heavy">Heavy equipment, printing presses, food trucks</option></select></div>
<div><label for="price">Item price ($)</label><input id="price" type="number" min="0" step="0.01" value="50"></div>
<div><label for="ship">Shipping the buyer pays ($)</label><input id="ship" type="number" min="0" step="0.01" value="8"></div>
<div><label for="tax">Buyer's sales tax (%)</label><input id="tax" type="number" min="0" step="0.1" value="7"></div>
<div><label for="cost">What the item cost you ($)</label><input id="cost" type="number" min="0" step="0.01" value="15"></div>
<div><label for="shipcost">What shipping costs you ($)</label><input id="shipcost" type="number" min="0" step="0.01" value="7"></div>
<div><label for="ad">Promoted Listings ad rate (%), if sold through an ad</label><input id="ad" type="number" min="0" step="0.1" value="0"></div>
<div><label for="ins">Insertion fee</label><select id="ins"><option value="0">Within my 250 free listings</option><option value="0.35">Over the free allowance ($0.35)</option></select></div>
<div><label for="intl">Buyer location</label><select id="intl"><option value="0">United States, or eBay International Shipping</option><option value="0.0165">Outside the US, I ship it myself (1.65%)</option></select></div>
<div><label for="std">Seller level</label><select id="std"><option value="0">Above Standard or Top Rated</option><option value="0.06">Below Standard (+6%)</option></select></div>
</div>
</div>
<h2>Result</h2>
<div class="tablewrap"><table id="out"></table></div>
<p class="note" id="hint"></p>
<h2>eBay's final value fee by category</h2>
<p>For US sellers without a Store. The percentage applies to the <strong>total sale amount</strong>: item price, handling, shipping the buyer pays and sales tax.</p>
<div class="tablewrap"><table>
<tr><th>Category</th><th>Rate</th><th>Above the step</th><th>The lower rate applies to</th></tr>
<tr><td>Most categories</td><td>13.6%</td><td>2.35% over $7,500</td><td>Only the part above</td></tr>
<tr><td>Books, movies, TV, music except vinyl</td><td>15.3%</td><td>2.35% over $7,500</td><td>Only the part above</td></tr>
<tr><td>Coins, comics, trading cards</td><td>13.25%</td><td>2.35% over $7,500</td><td>Only the part above</td></tr>
<tr><td>Guitars &amp; basses</td><td>6.7%</td><td>2.35% over $7,500</td><td>Only the part above</td></tr>
<tr><td>Watches, parts &amp; accessories</td><td>15% to $1,000</td><td>6.5% to $7,500, then 3%</td><td>Only the part above</td></tr>
<tr><td>Heavy equipment</td><td>3%</td><td>0.5% over $15,000</td><td>Only the part above</td></tr>
<tr><td>Women's bags &amp; handbags</td><td>15%</td><td>9% over $2,000</td><td><strong>The whole sale</strong></td></tr>
<tr><td>Jewelry (not watches)</td><td>15%</td><td>9% over $5,000</td><td><strong>The whole sale</strong></td></tr>
<tr><td>Bullion</td><td>13.6%</td><td>7% over $7,500</td><td><strong>The whole sale</strong></td></tr>
<tr><td>Athletic shoes</td><td>13.6%</td><td>8% from $150</td><td><strong>The whole sale</strong>, and no per-order fee</td></tr>
</table></div>
<p>Add a per-order fee of $0.30 for orders of $10 or less, or $0.40 above $10.</p>
<h2>Three things sellers miss</h2>
<ul>
<li><strong>You pay the fee on sales tax too.</strong> eBay collects the tax and you never receive it, but it is part of the total sale amount. On a $50 item with $8 shipping and 7% tax, that adds about $0.55 to the fee.</li>
<li><strong>In four categories, a slightly higher price can cost far less in fees.</strong> A handbag sale totalling $2,000 pays $300 (15%). At $2,001 the 9% rate covers the whole sale, and the fee drops to about $180. The same happens with jewelry at $5,000, bullion at $7,500 and athletic shoes at $150.</li>
<li><strong>Promoted Listings are charged on the total as well.</strong> A general campaign's ad rate applies to price, shipping and tax, and only when the item sells within 30 days of a click on the ad.</li>
</ul>
<h2>What this calculator leaves out</h2>
<p>It covers one item sold on eBay.com by a US seller without a Store. Basic and higher Store plans have lower rates in many categories. It doesn't include priority (pay-per-click) ads, optional listing upgrades, currency conversion or the surcharge for a very high "item not as described" rate. Insertion fees also differ in a few categories: heavy equipment is $20, while guitars and athletic shoes starting at $150 have none.</p>
<p>Writing the title? The <a href="/ebay-title-generator">eBay title generator</a> fits brand, model and details into 80 characters.</p>
<p>Selling on Etsy too? Use the <a href="/etsy-fee-calculator">Etsy fee calculator</a>. Getting photos ready? <a href="/ebay-photo-size">See eBay's photo rules</a> or <a href="/?preset=ebay">resize a batch for eBay</a>.</p>
<h2>Official sources</h2>
<ul>
<li><a href="https://www.ebay.com/help/selling/fees-credits-invoices/selling-fees?id=4822" rel="nofollow">eBay Help: Selling fees</a></li>
<li><a href="https://www.ebay.com/help/selling/ebay-advertising/promoted-listings/general-campaign-strategy?id=4164" rel="nofollow">eBay Help: General campaign strategy</a></li>
</ul>
<p class="note">Rates last checked December 2026. eBay changes them from time to time, so confirm on the pages above before you set prices.</p>
<script>
(function(){
// steps: [upTo, rate] charged on each part; whole: [limit, rate below, rate above] charged on everything
var C={
 most:{steps:[[7500,.136],[Infinity,.0235]]},media:{steps:[[7500,.153],[Infinity,.0235]]},coll:{steps:[[7500,.1325],[Infinity,.0235]]},
 guitar:{steps:[[7500,.067],[Infinity,.0235]],noIns:true},watch:{steps:[[1000,.15],[7500,.065],[Infinity,.03]]},heavy:{steps:[[15000,.03],[Infinity,.005]],ins:20},
 bags:{whole:[2000,.15,.09]},jewel:{whole:[5000,.15,.09]},bull:{whole:[7500,.136,.07]},shoes:{shoes:true}};
function $(i){return document.getElementById(i)}
function v(i){var x=parseFloat($(i).value);return isNaN(x)||x<0?0:x}
function r2(x){return Math.round((x+1e-9)*100)/100}
function fees(price){
 var c=C[$('cat').value],sub=price+v('ship'),tax=r2(sub*v('tax')/100),T=r2(sub+tax),fvf=0,per=T<=0?0:T<=10?.30:.40;
 if(c.steps){var from=0;c.steps.forEach(function(s){if(T>from)fvf+=(Math.min(T,s[0])-from)*s[1];from=s[0]})}
 else if(c.whole)fvf=T*(T>c.whole[0]?c.whole[2]:c.whole[1]);
 else{if(T>=150){fvf=T*.08;per=0}else fvf=T*.136}
 var ins=c.ins!==undefined?c.ins:(c.noIns||(c.shoes&&price>=150))?0:+$('ins').value;
 var o={T:T,tax:tax,sub:sub,fvf:r2(fvf),per:per,ins:ins,ad:r2(T*v('ad')/100),intl:r2(T*+$('intl').value),std:r2(T*+$('std').value)};
 o.total=r2(o.fvf+o.per+o.ins+o.ad+o.intl+o.std);o.profit=r2(sub-o.total-v('cost')-v('shipcost'));return o}
function m(x){return (x<0?'−':'')+'$'+Math.abs(x).toLocaleString('en-US',{minimumFractionDigits:2,maximumFractionDigits:2})}
function calc(){
 var f=fees(v('price')),rows=[['Buyer pays, including tax',m(f.T)],['Sales tax (goes to the state, not to you)',m(-f.tax)],
 ['Final value fee'+(f.T?' ('+(f.fvf/f.T*100).toFixed(2).replace(/\.?0+$/,'')+'% of the total)':''),m(-f.fvf)],['Per-order fee',m(-f.per)]];
 if(f.ins)rows.push(['Insertion fee',m(-f.ins)]);if(f.ad)rows.push(['Promoted Listings ad fee',m(-f.ad)]);
 if(f.intl)rows.push(['International fee (1.65%)',m(-f.intl)]);if(f.std)rows.push(['Below Standard surcharge (6%)',m(-f.std)]);
 rows.push(['<strong>Total eBay fees</strong>','<strong>'+m(-f.total)+'</strong>'],['Fees as % of item + shipping',f.sub?(f.total/f.sub*100).toFixed(1)+'%':'–'],
 ['Your costs (item + shipping)',m(-(v('cost')+v('shipcost')))],['<strong>Profit per sale</strong>','<strong>'+m(f.profit)+'</strong>'],['Profit margin',f.sub?(f.profit/f.sub*100).toFixed(1)+'%':'–']);
 $('out').innerHTML=rows.map(function(r){return '<tr><td>'+r[0]+'</td><td style="text-align:right">'+r[1]+'</td></tr>'}).join('');
 var lo=0,hi=1e6,txt='';
 if(fees(0).profit>=0)txt='Your costs are already covered by the shipping charge.';
 else if(fees(hi).profit<0)txt='At these rates, no price breaks even.';
 else{for(var i=0;i<60;i++){var mid=(lo+hi)/2;if(fees(mid).profit>=0)hi=mid;else lo=mid}txt='Break-even item price at this shipping charge: about '+m(Math.ceil(hi*100-1e-6)/100)+'.'}
 $('hint').textContent=txt;
}
['cat','price','ship','tax','cost','shipcost','ad','ins','intl','std'].forEach(function(i){$(i).addEventListener('input',calc);$(i).addEventListener('change',calc)});
calc();
})();
</script>
"""
guides["ebay-fee-calculator"]=("eBay Fee Calculator (2026): Fees, Profit and Break-Even Price", "Free eBay fee calculator for US sellers: 2026 final value fees by category, sales tax, per-order and ad fees, your profit and break-even price.", "legal", EBAYFEE)
RENAME = r"""
<h1>Batch rename product photos with SEO file names</h1>
<p class="lead">Turn camera names like <code>IMG_4821.JPG</code> into short, descriptive names like <code>blue-ceramic-coffee-mug-front.jpg</code> for a whole batch at once, and get matching alt text. The photos themselves are not re-saved, so there is no quality loss. Everything runs in your browser; your photos are never uploaded.</p>
<div class="card">
<div id="drop" class="drop" tabindex="0">Drop product photos here or click to choose (any image type)</div>
<input id="file" type="file" accept="image/*" multiple hidden>
<div class="controls">
<div style="grid-column:1/-1"><label for="kw">Describe the product (these words become the file name)</label><input id="kw" type="text" placeholder="e.g. blue ceramic coffee mug" maxlength="120"></div>
<div><label for="views">Photo labels, in order (optional, one per line)</label><textarea id="views" rows="4" placeholder="front&#10;back&#10;detail&#10;in use" style="width:100%;padding:9px 10px;border:1px solid var(--line);border-radius:8px;font:inherit"></textarea></div>
<div><label for="order">Photo order</label><select id="order"><option value="name" selected>Sort by original file name</option><option value="pick">Order I selected them in</option></select>
<label for="num" style="margin-top:10px">Numbering</label><select id="num"><option value="auto" selected>Number photos without a label</option><option value="always">Always add a number</option><option value="never">Never (labels must be unique)</option></select></div>
<div><label for="start">Start numbering at</label><input id="start" type="number" min="0" value="1">
<label for="prefix" style="margin-top:10px">Shop or brand prefix (optional)</label><input id="prefix" type="text" placeholder="e.g. clayhouse" maxlength="40"></div>
</div>
<p><button id="run" class="btn" disabled>Rename photos</button> <button id="zip" class="btn secondary" disabled>Download all as ZIP (Pro)</button> <button id="csv" class="btn secondary" disabled>Download CSV of names and alt text</button></p>
<p id="status" class="note" aria-live="polite"></p>
<div class="tablewrap"><table id="tbl" hidden><thead><tr><th>Original</th><th>New file name</th><th>Suggested alt text</th><th></th></tr></thead><tbody></tbody></table></div>
</div>
<p class="note">Free: up to 10 photos per batch, downloaded one by one. <a href="/pricing">Pro</a> unlocks unlimited batches and ZIP download on every ShopPhoto Kit tool. Already bought? <a href="/activate">Activate your key</a>.</p>
<h2>How the names are built</h2>
<ul>
<li>Words are lower-cased and joined with hyphens: <code>Blue Ceramic Coffee Mug</code> becomes <code>blue-ceramic-coffee-mug</code>.</li>
<li>Accents are simplified (<code>café</code> → <code>cafe</code>), punctuation is dropped, and letters from other alphabets are kept.</li>
<li>Each photo gets its label (<code>-front</code>, <code>-back</code>) or a number (<code>-1</code>, <code>-2</code>), so no two files share a name.</li>
<li>The extension is kept and tidied: <code>.JPG</code> and <code>.jpeg</code> become <code>.jpg</code>. The image data is copied byte for byte.</li>
</ul>
<h2>Do file names help SEO?</h2>
<p>A little, and mainly on your own site. Google's image guidelines say a file name "can give Google very light clues about the subject matter of the image" and recommend names that are "short, but descriptive", such as <code>my-new-black-kitten.jpg</code> instead of <code>IMG00023.JPG</code>. The same guidelines call alt text "the most important attribute" for describing an image, which is why this tool also suggests alt text you can paste into Shopify, WooCommerce or your website builder.</p>
<ul>
<li><strong>Your own store (Shopify, WooCommerce, Squarespace, Wix):</strong> worth doing. Product images can show up in Google Images, and descriptive names plus good alt text help.</li>
<li><strong>Etsy, Amazon and eBay:</strong> the marketplace stores its own copy of your photo, and shoppers don't see your file name. Renaming there is mostly about keeping your own files organised, so you can find the right photo next time.</li>
</ul>
<h2>Tips for good names and alt text</h2>
<ul>
<li>Use the words a shopper would search for: material, colour, product type. <code>handmade-oak-cutting-board</code> beats <code>product-final-v2</code>.</li>
<li>Keep it short. Three to six words is plenty; don't repeat keywords to stuff the name.</li>
<li>Describe what's in each photo in the alt text, for example "Oak cutting board shown from the side with juice groove". Edit the suggestions in the CSV before you paste them.</li>
<li>Next steps: <a href="/">resize the batch</a> for your marketplace, or <a href="/compress-photos-for-etsy">compress the files</a>. Note that those tools add the size to the file name, so rename last.</li>
</ul>
<h2>Official sources</h2>
<ul>
<li><a href="https://developers.google.com/search/docs/appearance/google-images" rel="nofollow">Google Search Central: Google image SEO best practices</a></li>
<li><a href="https://help.shopify.com/en/manual/products/product-media/add-alt-text" rel="nofollow">Shopify Help Center: Adding alt text to media</a></li>
</ul>
<script src="https://cdnjs.cloudflare.com/ajax/libs/jszip/3.10.1/jszip.min.js"></script>
<script>
(function(){
var FREE_LIMIT=10;function isPro(){try{return localStorage.getItem('spk_pro')==='1'}catch(e){return false}}
function $(i){return document.getElementById(i)}
var picked=[],rows=[],drop=$('drop'),input=$('file');
drop.onclick=function(){input.click()};drop.onkeydown=function(e){if(e.key==='Enter'||e.key===' ')input.click()};
drop.ondragover=function(e){e.preventDefault();drop.classList.add('over')};drop.ondragleave=function(){drop.classList.remove('over')};
drop.ondrop=function(e){e.preventDefault();drop.classList.remove('over');add(e.dataTransfer.files)};input.onchange=function(){add(input.files)};
function add(list){picked=[].slice.call(list).filter(function(f){return f.type.indexOf('image/')===0||/\.(heic|heif|avif|tiff?)$/i.test(f.name)});clear();
 var m=picked.length+' photo(s) selected.';if(!isPro()&&picked.length>FREE_LIMIT)m+=' The free version renames the first '+FREE_LIMIT+'. <a href="/pricing">Go Pro</a> for unlimited.';$('status').innerHTML=m;$('run').disabled=!picked.length}
function clear(){rows.forEach(function(r){if(r.url)URL.revokeObjectURL(r.url)});rows=[];$('tbl').hidden=true;$('tbl').tBodies[0].innerHTML='';$('zip').disabled=true;$('csv').disabled=true}
function slug(s){return (s||'').normalize('NFKD').replace(/[\u0300-\u036f]/g,'').toLowerCase().replace(/&/g,' and ').replace(/['\u2019]/g,'').replace(/[^\p{L}\p{N}]+/gu,'-').replace(/^-+|-+$/g,'')}
function ext(n){var m=/\.([^.]+)$/.exec(n);if(!m)return '';var e=m[1].toLowerCase();return '.'+(e==='jpeg'||e==='jpe'?'jpg':e==='tif'?'tiff':e)}
function nat(a,b){return a.name.localeCompare(b.name,undefined,{numeric:true,sensitivity:'base'})}
function esc(s){return s.replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
function cap(s){return s.charAt(0).toUpperCase()+s.slice(1)}
$('run').onclick=function(){
 var kwRaw=$('kw').value.trim(),base=slug(kwRaw);
 if(!base){$('status').textContent='Type a few words describing the product first.';$('kw').focus();return}
 var pre=slug($('prefix').value),mode=$('num').value,n0=parseInt($('start').value,10);if(isNaN(n0)||n0<0)n0=1;
 var labelsRaw=$('views').value.split(/\r?\n/).map(function(s){return s.trim()}).filter(Boolean);
 var list=picked.slice();if($('order').value==='name')list.sort(nat);
 var batch=isPro()?list:list.slice(0,FREE_LIMIT);clear();
 var used={},stem=(pre?pre+'-':'')+base,dup=0;
 batch.forEach(function(f,i){
  var lr=labelsRaw[i]||'',lab=slug(lr),parts=[stem];
  if(lab)parts.push(lab);
  if(mode==='always'||(mode==='auto'&&!lab))parts.push(String(n0+i));
  var name=parts.join('-'),e=ext(f.name),k=name+e,c=2;
  if(used[k])dup++;while(used[k]){name=parts.join('-')+'-'+c;k=name+e;c++}
  used[k]=1;
  var alt=cap(kwRaw.replace(/\s+/g,' '))+(lr?', '+lr:'');
  rows.push({file:f,name:k,alt:alt,orig:f.name});
 });
 var tb=$('tbl').tBodies[0],long=0;
 rows.forEach(function(r){r.url=URL.createObjectURL(r.file);if(r.name.length>80)long++;
  var tr=document.createElement('tr');tr.innerHTML='<td>'+esc(r.orig)+'</td><td><strong>'+esc(r.name)+'</strong></td><td>'+esc(r.alt)+'</td><td><a href="'+r.url+'" download="'+esc(r.name)+'">Download</a></td>';tb.appendChild(tr)});
 $('tbl').hidden=false;$('zip').disabled=!rows.length;$('csv').disabled=!rows.length;
 var m='Renamed '+rows.length+' photo(s).';
 if(dup)m+=' '+dup+' name(s) would have clashed, so a number was added.';
 if(long)m+=' <span class="warn">Some names are over 80 characters; consider fewer words.</span>';
 if(!isPro())m+=' Download each one below, or <a href="/pricing">go Pro</a> to get them all as one ZIP.';
 $('status').innerHTML=m};
function csvCell(s){return '"'+String(s).replace(/"/g,'""')+'"'}
$('csv').onclick=function(){var t='original_name,new_name,alt_text\r\n'+rows.map(function(r){return [r.orig,r.name,r.alt].map(csvCell).join(',')}).join('\r\n')+'\r\n',
 a=document.createElement('a');a.href=URL.createObjectURL(new Blob(['\ufeff'+t],{type:'text/csv'}));a.download='photo-names-and-alt-text.csv';a.click()};
$('zip').onclick=async function(){if(!isPro()){location.href='/pricing';return}var z=new JSZip();rows.forEach(function(r){z.file(r.name,r.file)});var b=await z.generateAsync({type:'blob'}),a=document.createElement('a');a.href=URL.createObjectURL(b);a.download=(slug($('kw').value)||'renamed-photos')+'.zip';a.click()};
})();
</script>
"""
guides["rename-product-photos"]=("Batch Rename Product Photos with SEO File Names (Free)", "Free batch renamer for product photos: turn IMG_4821.JPG into descriptive SEO file names like blue-ceramic-mug-front.jpg, with alt text suggestions. No quality loss, runs in your browser.", "legal", RENAME)
SHOPFEE = r"""
<h1>Shopify fee calculator (2026)</h1>
<div class="card"><strong>Quick answer:</strong> with Shopify Payments, a US store pays <strong>2.9% + 30¢</strong> per online card sale on Basic, <strong>2.7% + 30¢</strong> on Grow, <strong>2.5% + 30¢</strong> on Advanced and <strong>2.25% + 30¢</strong> on Plus, on top of the monthly plan. There is <strong>no extra transaction fee</strong> unless you use another payment provider; then Shopify adds 2%, 1%, 0.6% or 0.2%. Example: a $46 order on Basic costs $1.63 in card fees.</div>
<p class="lead">See what Shopify takes from each order, what you keep after your plan and costs, the price you need to break even, and which plan is cheapest at your sales volume. Rates are for US stores. Nothing you type leaves your browser.</p>
<div class="card">
<div class="controls">
<div><label for="plan">Shopify plan</label><select id="plan">
<option value="basic">Basic</option><option value="grow">Grow</option><option value="adv">Advanced</option><option value="plus">Plus</option></select></div>
<div><label for="bill">Billing</label><select id="bill"><option value="y">Yearly (cheaper per month)</option><option value="m">Monthly</option></select></div>
<div><label for="pay">How the customer pays</label><select id="pay">
<option value="std">Shopify Payments: US consumer card (Visa, Mastercard, Discover)</option>
<option value="prem">Shopify Payments: Amex or business card (premium rate)</option>
<option value="intl">Shopify Payments: card issued outside the US (+1%)</option>
<option value="third">Another payment provider instead of Shopify Payments</option></select></div>
<div id="tpwrap" hidden><label for="tpp">That provider's fee (% + $)</label><span style="display:flex;gap:6px"><input id="tpp" type="number" min="0" step="0.01" value="2.9" aria-label="Provider percent"><input id="tpf" type="number" min="0" step="0.01" value="0.30" aria-label="Provider fixed fee"></span></div>
<div><label for="fx">Customer pays in another currency</label><select id="fx"><option value="0">No, in US dollars</option><option value="0.015">Yes (Shopify's 1.5% conversion fee)</option></select></div>
<div><label for="price">Item price after discounts ($)</label><input id="price" type="number" min="0" step="0.01" value="40"></div>
<div><label for="ship">Shipping the customer pays ($)</label><input id="ship" type="number" min="0" step="0.01" value="6"></div>
<div><label for="tax">Sales tax charged (%)</label><input id="tax" type="number" min="0" step="0.1" value="0"></div>
<div><label for="cost">What the item cost you ($)</label><input id="cost" type="number" min="0" step="0.01" value="12"></div>
<div><label for="shipcost">What shipping costs you ($)</label><input id="shipcost" type="number" min="0" step="0.01" value="6"></div>
<div><label for="orders">Orders per month</label><input id="orders" type="number" min="1" step="1" value="50"></div>
<div><label for="apps">Paid apps and other monthly costs ($)</label><input id="apps" type="number" min="0" step="1" value="0"></div>
</div>
</div>
<h2>Per order</h2>
<div class="tablewrap"><table id="out"></table></div>
<p class="note" id="hint"></p>
<h2>Which plan is cheapest for you?</h2>
<p class="note" id="cmpnote"></p>
<div class="tablewrap"><table id="cmp"></table></div>
<h2>Shopify's US rates</h2>
<div class="tablewrap"><table>
<tr><th>Plan</th><th>Per month, billed yearly</th><th>Per month, billed monthly</th><th>Online card rate</th><th>Amex / business cards</th><th>In person (POS)</th><th>Fee if you use another provider</th></tr>
<tr><td>Basic</td><td>$29</td><td>$39</td><td>2.9% + 30¢</td><td>3.5% + 30¢</td><td>2.6% + 10¢</td><td>2%</td></tr>
<tr><td>Grow</td><td>$79</td><td>$105</td><td>2.7% + 30¢</td><td>3.3% + 30¢</td><td>2.5% + 10¢</td><td>1%</td></tr>
<tr><td>Advanced</td><td>$299</td><td>$399</td><td>2.5% + 30¢</td><td>3.1% + 30¢</td><td>2.4% + 10¢</td><td>0.6%</td></tr>
<tr><td>Plus</td><td colspan="2">From $2,300</td><td>2.25% + 30¢</td><td>2.95% + 30¢</td><td>2.3% + 10¢</td><td>0.2%</td></tr>
</table></div>
<p>Cards issued outside the US add 1%. In-person card payments that are keyed in by hand cost 3.5% + 10¢ (3.4% + 10¢ on Plus). If the customer pays in a currency other than US dollars, Shopify Payments adds a 1.5% currency conversion fee.</p>
<h2>Things that change the numbers</h2>
<ul>
<li><strong>Fees are charged on the whole order.</strong> The card rate applies to everything the customer pays, including shipping and sales tax. Shopify's transaction fee for outside providers uses the same total: products minus discounts, plus tax, plus shipping.</li>
<li><strong>"Premium" cards cost more.</strong> Shopify charges a higher rate for all domestic American Express cards and for commercial, corporate and business cards such as Visa Business. If many of your buyers are businesses, expect your average rate to sit between the two columns.</li>
<li><strong>Using another provider costs twice.</strong> You pay that provider's own fee and Shopify's transaction fee on top. With Shopify Payments as your only card provider, there is no transaction fee, and PayPal Express Checkout is exempt too.</li>
<li><strong>Upgrading pays for itself only at higher volume.</strong> Grow saves 0.2% on card sales but costs $50 more a month on yearly billing, so it starts to pay off around $25,000 a month in standard card sales (about $33,000 on monthly billing). Advanced needs far more. The table above runs this for your own numbers.</li>
</ul>
<h2>What this calculator leaves out</h2>
<p>In-person (POS) payments (their rates are in the table above); Shop Pay Installments; manually keyed card payments, which cost more; Shopify Tax fees once a store passes its free sales allowance; chargebacks, refunds and duties; and shipping label discounts. Rates differ outside the United States. Plus pricing depends on your contract.</p>
<h2 id="100-dollar-sale">How much does Shopify take from a $100 sale?</h2>
<p><strong>$3.20 on the Basic plan</strong>, so you receive $96.80. That's for a standard US card, paid online through Shopify Payments, when $100 is the full order total including shipping and tax.</p>
<div class="tablewrap"><table>
<tr><th>Plan</th><th>Card fee on $100</th><th>You receive</th></tr>
<tr><td>Basic</td><td>2.9% + 30¢ = $3.20</td><td>$96.80</td></tr>
<tr><td>Grow</td><td>2.7% + 30¢ = $3.00</td><td>$97.00</td></tr>
<tr><td>Advanced</td><td>2.5% + 30¢ = $2.80</td><td>$97.20</td></tr>
<tr><td>Plus</td><td>2.25% + 30¢ = $2.55</td><td>$97.45</td></tr>
</table></div>
<p>The monthly plan comes on top. If you take the payment through another provider on Basic, Shopify charges 2% ($2.00), and the provider charges its own card fee.</p>
<h2>Common questions</h2>
<h3>How much does Shopify take per sale?</h3>
<p>Two things: the monthly plan, and a card fee on every order paid through Shopify Payments. On Basic the card fee is 2.9% + 30¢ of the full order total, so a $40 item with $6 shipping ($46) costs $1.63. Shopify itself takes no commission on top when you use Shopify Payments.</p>
<h3>What are Shopify's transaction fees?</h3>
<p>"Transaction fee" on Shopify means the extra charge for using a payment provider other than Shopify Payments: 2% on Basic, 1% on Grow, 0.6% on Advanced and 0.2% on Plus, on top of that provider's own fee. Choose "Another payment provider" above to see both together.</p>
<h3>Is it worth upgrading from Basic to Grow?</h3>
<p>Only for the lower card rate if you sell a lot: on yearly billing Grow pays off at roughly $25,000 a month in standard card sales. Enter your own orders and price above and the plan table shows which plan costs you least in total.</p>
<h2>Selling the same products on marketplaces too?</h2>
<p>Each channel wants different photos: 2048 px squares for Shopify, 2000 px for Etsy and Amazon (with a pure white main image), 1600 px for eBay. <a href="/multi-marketplace-photos">ShopPhoto Kit makes every set from one batch</a>, in your browser. Free for 10 photos at a time; <a href="/pricing">Pro ($19 once)</a> removes the limit and downloads everything as one ZIP sorted by marketplace.</p>
<p>Compare fees there with the <a href="/etsy-fee-calculator">Etsy fee calculator</a> or the <a href="/ebay-fee-calculator">eBay fee calculator</a>. Getting photos ready for your store? <a href="/shopify-image-size">See Shopify's image sizes</a> or <a href="/?preset=shopify">resize a batch for Shopify</a>.</p>
<h2>Official sources</h2>
<ul>
<li><a href="https://www.shopify.com/pricing" rel="nofollow">Shopify pricing (plans, card rates, transaction fees)</a></li>
<li><a href="https://help.shopify.com/en/manual/payments/shopify-payments/transactions/credit-card-rates" rel="nofollow">Shopify Help Center: Shopify Payments rates by card type</a></li>
<li><a href="https://help.shopify.com/en/manual/your-account/manage-billing/billing-charges/types-of-charges/third-party-charges/third-party-transaction-fees" rel="nofollow">Shopify Help Center: Third-party transaction fees</a></li>
<li><a href="https://help.shopify.com/en/manual/international/pricing/fees" rel="nofollow">Shopify Help Center: Currency conversion fees</a></li>
</ul>
<p class="note">Rates last checked December 2026. Shopify changes them from time to time, so confirm on the pages above, or under Settings &gt; Payments in your admin, before you set prices.</p>
<script>
(function(){
var P={basic:{n:'Basic',y:29,m:39,std:.029,prem:.035,tp:.02},grow:{n:'Grow',y:79,m:105,std:.027,prem:.033,tp:.01},
 adv:{n:'Advanced',y:299,m:399,std:.025,prem:.031,tp:.006},plus:{n:'Plus',y:2300,m:2300,std:.0225,prem:.0295,tp:.002}};
function $(i){return document.getElementById(i)}
function v(i){var x=parseFloat($(i).value);return isNaN(x)||x<0?0:x}
function r2(x){return Math.round((x+1e-9)*100)/100}
function m(x){return (x<0?'−':'')+'$'+Math.abs(x).toLocaleString('en-US',{minimumFractionDigits:2,maximumFractionDigits:2})}
function fees(price,key){
 var p=P[key],pay=$('pay').value,sub=price+v('ship'),tax=r2(sub*v('tax')/100),T=r2(sub+tax),o={T:T,tax:tax,sub:sub,proc:0,tpf:0,fx:0};
 if(T>0){
  if(pay==='third'){o.proc=r2(T*v('tpp')/100+v('tpf'));o.tpf=r2(T*p.tp)}
  else{o.proc=r2(T*(pay==='prem'?p.prem:p.std+(pay==='intl'?.01:0))+.30);o.fx=r2(T*+$('fx').value)}
 }
 var ord=Math.max(1,Math.round(v('orders')));o.monthly=(($('bill').value==='y'?p.y:p.m)+v('apps'));o.share=r2(o.monthly/ord);
 o.fees=r2(o.proc+o.tpf+o.fx);o.profit=r2(sub-o.fees-o.share-v('cost')-v('shipcost'));o.ord=ord;return o}
function calc(){
 var key=$('plan').value,pay=$('pay').value;$('tpwrap').hidden=pay!=='third';$('fx').disabled=pay==='third';
 var f=fees(v('price'),key),rows=[['Customer pays, including tax',m(f.T)]];
 if(f.tax)rows.push(['Sales tax (you pass it to the state)',m(-f.tax)]);
 rows.push([pay==='third'?'Payment provider fee':'Shopify Payments card fee',m(-f.proc)]);
 if(pay==='third')rows.push(['Shopify transaction fee ('+(P[key].tp*100)+'%)',m(-f.tpf)]);
 if(f.fx)rows.push(['Currency conversion (1.5%)',m(-f.fx)]);
 rows.push(['<strong>Fees on this order</strong>','<strong>'+m(-f.fees)+'</strong>'],['Fees as % of item + shipping',f.sub?(f.fees/f.sub*100).toFixed(1)+'%':'–'],
 ['Plan'+(v('apps')?' and apps':'')+' spread over '+f.ord+' orders',m(-f.share)],['Your costs (item + shipping)',m(-(v('cost')+v('shipcost')))],
 ['<strong>Profit per order</strong>','<strong>'+m(f.profit)+'</strong>'],['Profit margin',f.sub?(f.profit/f.sub*100).toFixed(1)+'%':'–'],
 ['Profit per month ('+f.ord+' orders)',m(r2(f.profit*f.ord))]);
 $('out').innerHTML=rows.map(function(r){return '<tr><td>'+r[0]+'</td><td style="text-align:right">'+r[1]+'</td></tr>'}).join('');
 var lo=0,hi=1e6,txt;
 if(fees(0,key).profit>=0)txt='Your costs are already covered by the shipping charge.';
 else if(fees(hi,key).profit<0)txt='At these rates, no price breaks even.';
 else{for(var i=0;i<60;i++){var mid=(lo+hi)/2;if(fees(mid,key).profit>=0)hi=mid;else lo=mid}txt='Break-even item price at '+f.ord+' orders a month: about '+m(Math.ceil(hi*100-1e-6)/100)+'.'}
 $('hint').textContent=txt;
 var best=null,cr=['basic','grow','adv','plus'].map(function(k){var g=fees(v('price'),k),c=r2(g.monthly-v('apps')+g.fees*g.ord);if(best===null||c<best)best=c;return [k,g,c]});
 $('cmp').innerHTML='<tr><th>Plan</th><th>Plan fee</th><th>Order fees</th><th>Total per month</th></tr>'+cr.map(function(r){var g=r[1],b=r[2]===best;
  return '<tr><td>'+(b?'<strong>':'')+P[r[0]].n+(r[0]==='plus'?' (from)':'')+(b?'</strong> (cheapest)':'')+'</td><td>'+m(g.monthly-v('apps'))+'</td><td>'+m(r2(g.fees*g.ord))+'</td><td>'+(b?'<strong>':'')+m(r[2])+(b?'</strong>':'')+'</td></tr>'}).join('');
 $('cmpnote').textContent=f.ord+' orders of '+m(f.T)+' = '+m(r2(f.T*f.ord))+' in sales a month, paid as chosen above, with '+($('bill').value==='y'?'yearly':'monthly')+' billing. Plans also differ in features such as staff accounts and reports.';
}
['plan','bill','pay','tpp','tpf','fx','price','ship','tax','cost','shipcost','orders','apps'].forEach(function(i){$(i).addEventListener('input',calc);$(i).addEventListener('change',calc)});
calc();
})();
</script>
"""
guides["shopify-fee-calculator"]=("Shopify Fee Calculator 2026: Transaction and Card Fees by Plan", "How much Shopify takes per sale in 2026: card rates by plan (2.9% + 30¢ on Basic), Amex and international cards, third-party transaction fees, profit per order, break-even price and the cheapest plan for your volume.", "legal", SHOPFEE)
HEIC = r"""
<h1>Bulk HEIC to JPG converter</h1>
<p class="lead">Convert a whole batch of iPhone HEIC photos to JPG at once, at full size. It runs in your browser, so your photos are never uploaded and there's nothing to install. WebP, AVIF and PNG files work too.</p>
<p class="note"><strong>New Etsy rule:</strong> most listings need one unedited photo of the real item. Resizing, cropping and watermarks are allowed without AI. <a href="/etsy-unedited-photo">Check your photos</a>.</p>
<div class="card">
<div id="drop" class="drop" tabindex="0">Drop HEIC, WebP, AVIF or PNG photos here or click to choose</div>
<input id="file" type="file" accept="image/*,.heic,.heif,.avif" multiple hidden>
<div class="controls">
<div><label for="fmt">Convert to</label><select id="fmt"><option value="image/jpeg|0.92" selected>JPG, high quality (92)</option><option value="image/jpeg|0.85">JPG, smaller files (85)</option><option value="image/jpeg|1">JPG, maximum quality (100)</option><option value="image/png|1">PNG (lossless, larger)</option></select></div>
<div><label for="max">Size</label><select id="max"><option value="0" selected>Keep original size</option><option value="4000">Longest side up to 4000 px</option><option value="3000">Longest side up to 3000 px</option><option value="2000">Longest side up to 2000 px</option></select></div>
<div><label for="bg">Transparent areas</label><select id="bg"><option value="#ffffff" selected>Fill with white</option><option value="keep">Keep transparent (PNG only)</option></select></div>
</div>
<p><button id="run" class="btn" disabled>Convert photos</button> <button id="zip" class="btn secondary" disabled>Download all as ZIP</button></p>
<p id="status" class="note" aria-live="polite"></p>
<div id="grid" class="grid"></div>
</div>
<p class="note">Free: up to 50 photos per batch, with ZIP download. <a href="/pricing">Pro</a> removes the limit here and on every ShopPhoto Kit tool. Already bought? <a href="/activate">Activate your key</a>.</p>
<h2>How to convert HEIC to JPG in bulk</h2>
<ol>
<li>Get the photos onto your computer, or open this page on your phone.</li>
<li>Drop them all into the box above. In the file window you can press Ctrl+A (Cmd+A on a Mac) to select a whole folder.</li>
<li>Keep "JPG, high quality" and "Keep original size", then press <strong>Convert photos</strong>.</li>
<li>Press <strong>Download all as ZIP</strong>, or save photos one by one. Your HEIC originals aren't changed.</li>
</ol>
<div class="tablewrap"><table>
<tr><th></th><th>Free</th><th><a href="/pricing">Pro</a>, $19 once</th></tr>
<tr><td>Photos per batch</td><td>50, as many batches as you like</td><td>Unlimited</td></tr>
<tr><td>Download</td><td>One by one or all in one ZIP</td><td>The same</td></tr>
<tr><td>Quality, size, watermark</td><td>High quality, original size, no watermark</td><td>The same</td></tr>
<tr><td><a href="/multi-marketplace-photos">Sizes for every marketplace in one go</a></td><td>10 photos, downloaded one by one</td><td>Unlimited, one ZIP with a folder per marketplace</td></tr>
</table></div>
<h2>Do you need to convert HEIC for your marketplace?</h2>
<p>Not always. Etsy, eBay and Shopify now accept HEIC uploads. Amazon does not, and neither do many other sites, desktop apps and print or wholesale partners. Here is what each platform's help pages list:</p>
<div class="tablewrap"><table>
<tr><th>Platform</th><th>Accepted photo files</th><th>HEIC?</th><th>WebP / AVIF?</th></tr>
<tr><td><a href="/amazon-image-requirements">Amazon</a></td><td>JPEG, TIFF, PNG, non-animated GIF</td><td>No</td><td>No</td></tr>
<tr><td><a href="/etsy-image-size">Etsy</a></td><td>.jpg, .gif, .png, .svg, .heic (no animated GIFs or transparent PNGs)</td><td>Yes</td><td>Not listed</td></tr>
<tr><td><a href="/ebay-photo-size">eBay</a></td><td>JPEG, PNG, GIF, TIFF, BMP, WEBP, HEIC, AVIF; 12 MB per photo</td><td>Yes</td><td>Yes</td></tr>
<tr><td><a href="/shopify-image-size">Shopify</a></td><td>PNG or JPEG recommended; TIFF, BMP, GIF, SVG, HEIC and WebP also accepted</td><td>Yes</td><td>WebP yes, AVIF not listed</td></tr>
</table></div>
<p>Even where HEIC is accepted, converting first is often simpler: you can edit, resize, watermark and check the files with any tool, and you send the same JPG to every channel. JPG is also the safest choice for wholesale line sheets, print-on-demand mockups and email.</p>
<h2>What the converter does</h2>
<ul>
<li><strong>Reads</strong> HEIC and HEIF photos from iPhone and iPad, plus WebP, AVIF, PNG and JPG. Browsers other than Safari can't open HEIC by themselves, so the tool decodes it on your device with the open-source libheif library (about 3 MB, loaded only when you add a HEIC file).</li>
<li><strong>Keeps the original size</strong> by default, or shrinks the longest side to 4000, 3000 or 2000 px. It never enlarges a photo.</li>
<li><strong>Fills transparency with white</strong>, because JPG has no transparency and Etsy doesn't support transparent PNGs. Choose PNG and <em>Keep transparent</em> if you need the cut-out.</li>
<li><strong>Drops photo metadata.</strong> The new files don't carry the original EXIF data, which on phone photos can include the GPS location where the photo was taken.</li>
<li><strong>Keeps the file name</strong> and changes the extension: <code>IMG_4821.HEIC</code> becomes <code>IMG_4821.jpg</code>. Give them better names afterwards with the <a href="/rename-product-photos">batch photo renamer</a>.</li>
</ul>
<h2>Stop your iPhone saving HEIC</h2>
<p>Apple's instructions: open Settings, tap Camera, tap Formats, then tap <strong>Most Compatible</strong>. New photos are then saved as JPEG. Photos you already took stay HEIC, so convert those here. The trade-off is file size: Apple notes that HEIF saves space compared with JPEG.</p>
<h2>Next steps</h2>
<ul>
<li><a href="/">Resize the batch</a> to Etsy, Amazon, eBay or Shopify sizes.</li>
<li><a href="/square-white-background">Put products on a square white background</a> for Amazon main images.</li>
<li><a href="/compress-photos-for-etsy">Compress the JPGs under 1 MB</a> so they upload quickly.</li>
<li><a href="/product-photo-checker">Check the batch</a> against each marketplace's size and file rules.</li>
</ul>
<h2>Official sources</h2>
<ul>
<li><a href="https://sellercentral.amazon.com/gp/help/external/G1881" rel="nofollow">Amazon Seller Central: Product image requirements</a></li>
<li><a href="https://help.etsy.com/hc/articles/115015663347" rel="nofollow">Etsy Help: Requirements and best practices for images</a></li>
<li><a href="https://www.ebay.com/help/selling/listings/adding-pictures-listings?id=4148" rel="nofollow">eBay Help: Adding pictures to your listings</a></li>
<li><a href="https://help.shopify.com/en/manual/products/product-media/product-media-types" rel="nofollow">Shopify Help Center: Product media types</a></li>
<li><a href="https://support.apple.com/116944" rel="nofollow">Apple Support: Using HEIF or HEVC media on Apple devices</a></li>
</ul>
<p class="note">Formats last checked December 2026. HEIC decoding uses <a href="https://github.com/hoppergee/heic-to" rel="nofollow">heic-to</a> and <a href="https://github.com/strukturag/libheif" rel="nofollow">libheif</a> (LGPL-3.0), served unmodified; see <a href="/vendor/LICENSES.txt">licenses</a>.</p>
<script src="https://cdnjs.cloudflare.com/ajax/libs/jszip/3.10.1/jszip.min.js"></script>
<script>
(function(){
var FREE_LIMIT=50;function isPro(){try{return localStorage.getItem('spk_pro')==='1'}catch(e){return false}}
function $(i){return document.getElementById(i)}
var files=[],outputs=[],drop=$('drop'),input=$('file'),lib=null;
drop.onclick=function(){input.click()};drop.onkeydown=function(e){if(e.key==='Enter'||e.key===' ')input.click()};
drop.ondragover=function(e){e.preventDefault();drop.classList.add('over')};drop.ondragleave=function(){drop.classList.remove('over')};
drop.ondrop=function(e){e.preventDefault();drop.classList.remove('over');add(e.dataTransfer.files)};input.onchange=function(){add(input.files)};
function isHeic(f){return /\.(heic|heif)$/i.test(f.name)||/heic|heif/i.test(f.type)}
function isImg(f){return f.type.indexOf('image/')===0||/\.(heic|heif|avif|webp|png|jpe?g)$/i.test(f.name)}
function kb(n){return n>=1048576?(n/1048576).toFixed(1)+' MB':Math.max(1,Math.round(n/1024))+' KB'}
function esc(s){return s.replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
function add(list){files=[].slice.call(list).filter(isImg);clear();
 var h=files.filter(isHeic).length,m=files.length+' photo(s) selected'+(h?', '+h+' HEIC':'')+'.';
 if(!isPro()&&files.length>FREE_LIMIT)m+=' The free version converts the first '+FREE_LIMIT+'. <a href="/pricing">Go Pro</a> for unlimited.';
 $('status').innerHTML=m;$('run').disabled=!files.length}
function clear(){outputs.forEach(function(o){URL.revokeObjectURL(o.url)});outputs=[];$('grid').innerHTML='';$('zip').disabled=true}
function img(b){return new Promise(function(res,rej){var u=URL.createObjectURL(b),i=new Image();i.onload=function(){res(i)};i.onerror=function(){URL.revokeObjectURL(u);rej(new Error('bad'))};i.src=u})}
function loadLib(){if(lib)return lib;lib=new Promise(function(res,rej){var s=document.createElement('script');s.src='/vendor/heic-to-1.6.7.js';s.onload=function(){res(window.HeicTo)};s.onerror=function(){lib=null;rej(new Error('Could not load the HEIC decoder. Check your connection and try again.'))};document.head.appendChild(s)});return lib}
async function decode(f){
 try{var i=await img(f);return {s:i,w:i.naturalWidth,h:i.naturalHeight,done:function(){URL.revokeObjectURL(i.src)}}}catch(e){if(!isHeic(f))throw new Error(f.name+': this browser cannot read this file type.')}
 var H=await loadLib(),b;
 try{b=await H({blob:f,type:'bitmap'})}catch(e){throw new Error(f.name+': not a readable HEIC photo.')}
 return {s:b,w:b.width,h:b.height,done:function(){b.close&&b.close()}}}
$('run').onclick=async function(){
 var fm=$('fmt').value.split('|'),type=fm[0],q=+fm[1],ext=type==='image/png'?'png':'jpg',max=+$('max').value,keep=$('bg').value==='keep'&&type==='image/png';
 var batch=isPro()?files:files.slice(0,FREE_LIMIT),errs=[],used={};
 $('run').disabled=true;clear();
 for(var k=0;k<batch.length;k++){var f=batch[k];
  $('status').textContent='Converting '+(k+1)+' of '+batch.length+(isHeic(f)?' (HEIC can take a few seconds per photo)':'')+'…';
  try{var D=await decode(f),w=D.w,h=D.h,s=max?Math.min(1,max/Math.max(w,h)):1;
   var W=Math.max(1,Math.round(w*s)),H=Math.max(1,Math.round(h*s)),c=document.createElement('canvas');c.width=W;c.height=H;var x=c.getContext('2d');
   if(!keep){x.fillStyle='#ffffff';x.fillRect(0,0,W,H)}x.imageSmoothingQuality='high';x.drawImage(D.s,0,0,W,H);D.done();
   var b=await new Promise(function(r){c.toBlob(r,type,q)});if(!b)throw new Error(f.name+': the browser ran out of memory. Try a smaller size.');
   var base=f.name.replace(/\.[^.]+$/,'')||'photo',name=base+'.'+ext,n=2;while(used[name.toLowerCase()]){name=base+'-'+n+'.'+ext;n++}used[name.toLowerCase()]=1;
   var u=URL.createObjectURL(b);outputs.push({name:name,blob:b,url:u});
   var d=document.createElement('div');d.className='thumb';d.innerHTML='<img src="'+u+'" alt=""><a href="'+u+'" download="'+esc(name)+'">Download</a><br>'+esc(name)+'<br><span class="note">'+W+' × '+H+' · '+kb(f.size)+' → '+kb(b.size)+'</span>';$('grid').appendChild(d)}
  catch(e){errs.push(e.message)}
  await new Promise(function(r){setTimeout(r,0)})}
 var m='Done: converted '+outputs.length+' of '+batch.length+' photo(s).';
 if(errs.length)m+=' <span class="warn">'+errs.map(esc).join(' ')+'</span>';
 if(outputs.length)m+=' Selling these items? <a href="/multi-marketplace-photos">Make Etsy, Amazon, Shopify and eBay sizes from this batch</a>.';
 $('status').innerHTML=m;$('run').disabled=false;$('zip').disabled=!outputs.length};
$('zip').onclick=async function(){var z=new JSZip();outputs.forEach(function(o){z.file(o.name,o.blob)});var b=await z.generateAsync({type:'blob'}),a=document.createElement('a');a.href=URL.createObjectURL(b);a.download='shopphoto-kit-converted.zip';a.click()};
})();
</script>
"""
guides["heic-to-jpg"]=("Bulk HEIC to JPG Converter (No Upload, Full Quality)", "Convert iPhone HEIC photos to JPG in bulk, in your browser. No upload, no install, no watermark, original size kept. Free for 50 photos at a time, with ZIP download.", "legal", HEIC)
MULTI = r"""
<h1>Resize one batch of photos for every marketplace</h1>
<p class="lead">Sell the same product on Etsy, Amazon, Shopify and eBay? Drop your photos in once and get a correctly sized set for each, sorted into folders. iPhone HEIC photos work too. Everything runs in your browser; your photos are never uploaded. <a href="/de" lang="de">Deutsch</a> · <a href="/es" lang="es">Español</a> · <a href="/fr" lang="fr">Français</a> · <a href="/zh" lang="zh">中文</a></p>
<div class="card">
<div id="drop" class="drop" tabindex="0" role="button">Drop product photos here or click to choose (JPG, PNG, WebP, HEIC)</div>
<input id="file" type="file" accept="image/*,.heic,.heif" multiple hidden>
<fieldset style="border:0;padding:0;margin:18px 0 0"><legend class="note" style="padding:0">Make a set for</legend>
<div class="mk" id="mk">
<label><input type="checkbox" value="etsy" checked> <span><strong>Etsy</strong><br>2000×2000, under 1 MB</span></label>
<label><input type="checkbox" value="amazon" checked> <span><strong>Amazon</strong><br>2000×2000, white edges</span></label>
<label><input type="checkbox" value="shopify" checked> <span><strong>Shopify</strong><br>2048×2048</span></label>
<label><input type="checkbox" value="ebay" checked> <span><strong>eBay</strong><br>1600 px long side, no added edges</span></label>
<label><input type="checkbox" value="instagram"> <span><strong>Instagram</strong><br>1080×1350 portrait</span></label>
</div></fieldset>
<div class="controls">
<div><label for="mode">Photos that aren't square</label><select id="mode"><option value="pad">Keep the whole photo, fill the edges</option><option value="cover">Fill the frame, crop the edges</option></select></div>
<div><label for="shape">Etsy shape</label><select id="shape"><option value="sq">Square 2000×2000</option><option value="land">Landscape 4:3, 2668×2000</option></select></div>
<div><label for="bg">Edge color (Amazon is always white)</label><select id="bg"><option value="#ffffff">White</option><option value="#f5f5f5">Light grey</option><option value="#000000">Black</option></select></div>
<div><label for="base">Product name for the files (optional)</label><input id="base" type="text" maxlength="60" placeholder="e.g. blue ceramic mug"></div>
</div>
<p><button id="run" class="btn" disabled>Make all sets</button> <button id="zip" class="btn secondary" disabled>Download all folders as ZIP (Pro)</button></p>
<p id="status" class="note" aria-live="polite"></p>
<p id="warns" class="note warn"></p>
<div id="res"></div>
</div>
<p class="note">Free: up to 10 photos per batch for every marketplace, downloaded one by one. <a href="/pricing">Pro</a> is a one-time $19 for unlimited photos and one ZIP with a folder per marketplace, on this and every other ShopPhoto Kit tool. Already bought? <a href="/activate">Activate your key</a>.</p>
<h2>What you get</h2>
<p><img src="/sample-sets.webp" width="1600" height="640" alt="One product photo turned into four folders: Etsy, Amazon, Shopify and eBay, each at its own size" style="width:100%;height:auto;border-radius:10px"></p>
<p class="note">Sample picture. Each photo in your batch gets the same set.</p>
<div class="tablewrap"><table>
<tr><th>Folder</th><th>Size</th><th>Why</th></tr>
<tr><td><a href="/etsy-image-size">etsy</a></td><td>2000×2000 or 2668×2000 JPG, under 1 MB</td><td>Etsy recommends at least 2,000 px on both sides, and warns that files over 1 MB may not finish uploading on slow connections.</td></tr>
<tr><td><a href="/amazon-image-requirements">amazon</a></td><td>2000×2000 JPG, white edges</td><td>Large enough for zoom, which needs more than 1,000 px. Added edges are pure white to match the main-image rule.</td></tr>
<tr><td><a href="/shopify-image-size">shopify</a></td><td>2048×2048 JPG</td><td>The common choice for sharp zoom, and equal shapes keep your product grid even.</td></tr>
<tr><td><a href="/ebay-photo-size">ebay</a></td><td>1600 px on the longest side, original shape</td><td>eBay recommends about 1,600 px and doesn't allow borders, so no edges are added.</td></tr>
<tr><td>instagram</td><td>1080×1350 JPG</td><td>A portrait post that takes up more of the feed than a square.</td></tr>
</table></div>
<h2>What it doesn't do</h2>
<ul>
<li><strong>It doesn't remove backgrounds.</strong> Amazon's main image needs a pure white background behind the product, not only at the edges. If yours is slightly grey, run it through the <a href="/square-white-background">white background tool</a>.</li>
<li><strong>It can't add detail to small photos.</strong> A 900 px photo will reach 2,000 px but look soft. The tool names the photos this affects so you can reshoot or leave them out.</li>
</ul>
<p>Use Microsoft Edge? The free <a href="/browser-extension">browser extension</a> does batches of up to 10 and checks your title length while you write the listing.</p>
<h2>Listing the same product in several places</h2>
<ol>
<li>Pick your best photos and put the main one first, so the numbers in the file names match your listing order.</li>
<li>Type a product name such as <em>blue ceramic mug</em>. Files come out as <code>blue-ceramic-mug-01.jpg</code> in each folder.</li>
<li>Upload each folder to its marketplace.</li>
<li>Check the text too: <a href="/listing-title-checker">see if your title fits</a> Amazon's 75 characters, eBay's 80 and Etsy's 140.</li>
</ol>
<p class="note">Size rules last checked December 2026. Each guide linked above lists the official sources. HEIC decoding uses heic-to and libheif (LGPL-3.0); see <a href="/vendor/LICENSES.txt">licenses</a>.</p>
<style>.mk{display:grid;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));gap:10px;margin-top:6px}.mk label{display:flex;gap:9px;align-items:flex-start;border:1px solid var(--line);border-radius:10px;padding:10px 12px;color:var(--fg);cursor:pointer;margin:0;line-height:1.4}.mk input{margin-top:3px}.mk label:has(input:checked){border-color:var(--accent);background:#f0f7f4}.row{display:grid;grid-template-columns:72px 1fr;gap:12px;align-items:center;border-top:1px solid var(--line);padding:10px 0;font-size:14px}.row img{width:72px;height:72px;object-fit:contain;background:#f3f3ef;border-radius:6px}.row .n{word-break:break-all}.row a{margin-right:14px;white-space:nowrap}</style>
<script src="https://cdnjs.cloudflare.com/ajax/libs/jszip/3.10.1/jszip.min.js"></script>
<script>
(function(){
var FREE_LIMIT=10;function isPro(){try{return localStorage.getItem('spk_pro')==='1'}catch(e){return false}}
function $(i){return document.getElementById(i)}
var files=[],outputs=[],urls=[],lib=null,busy=false,drop=$('drop'),input=$('file');
var LABEL={etsy:'Etsy',amazon:'Amazon',shopify:'Shopify',ebay:'eBay',instagram:'Instagram'};
drop.onclick=function(){input.click()};drop.onkeydown=function(e){if(e.key==='Enter'||e.key===' '){e.preventDefault();input.click()}};
drop.ondragover=function(e){e.preventDefault();drop.classList.add('over')};drop.ondragleave=function(){drop.classList.remove('over')};
drop.ondrop=function(e){e.preventDefault();drop.classList.remove('over');add(e.dataTransfer.files)};input.onchange=function(){add(input.files);input.value=''};
$('mk').onchange=ready;
function isHeic(f){return /\.(heic|heif)$/i.test(f.name)||/heic|heif/i.test(f.type)}
function sets(){return [].map.call(document.querySelectorAll('#mk input:checked'),function(x){return x.value})}
function ready(){$('run').disabled=busy||!files.length||!sets().length}
function clear(){urls.forEach(function(u){URL.revokeObjectURL(u)});urls=[];outputs=[];$('res').innerHTML='';$('warns').textContent='';$('zip').disabled=true}
function add(list){if(busy)return;files=[].slice.call(list).filter(function(f){return f.type.indexOf('image/')===0||isHeic(f)});clear();
 var m=files.length+' photo(s) selected.';if(!isPro()&&files.length>FREE_LIMIT)m+=' The free version processes the first '+FREE_LIMIT+'. <a href="/pricing">Go Pro</a> for unlimited.';$('status').innerHTML=m;ready()}
function loadLib(){if(lib)return lib;lib=new Promise(function(res,rej){var t=document.createElement('script');t.src='/vendor/heic-to-1.6.7.js';t.onload=function(){res(window.HeicTo)};t.onerror=function(){lib=null;rej(new Error('Could not load the HEIC decoder. Check your connection and try again.'))};document.head.appendChild(t)});return lib}
function img(b){return new Promise(function(res,rej){var u=URL.createObjectURL(b),i=new Image();i.onload=function(){res({s:i,w:i.naturalWidth,h:i.naturalHeight,done:function(){URL.revokeObjectURL(u)}})};i.onerror=function(){URL.revokeObjectURL(u);rej(new Error('unreadable'))};i.src=u})}
async function open(f){try{return await img(f)}catch(e){if(!isHeic(f))throw new Error('this file could not be opened')}
 var H=await loadLib(),b;try{b=await H({blob:f,type:'bitmap'})}catch(e){throw new Error('this HEIC file could not be decoded')}
 return {s:b,w:b.width,h:b.height,done:function(){if(b.close)b.close()}}}
function spec(k,w,h){
 if(k==='etsy')return $('shape').value==='land'?{W:2668,H:2000,max:1e6}:{W:2000,H:2000,max:1e6};
 if(k==='amazon')return {W:2000,H:2000,bg:'#ffffff'};
 if(k==='shopify')return {W:2048,H:2048};
 if(k==='instagram')return {W:1080,H:1350};
 var r=1600/Math.max(w,h);return {W:Math.max(1,Math.round(w*r)),H:Math.max(1,Math.round(h*r)),exact:true}}
function blob(c,q){return new Promise(function(r){c.toBlob(r,'image/jpeg',q)})}
async function make(p,k,mode,bg){
 var t=spec(k,p.w,p.h),c=document.createElement('canvas');c.width=t.W;c.height=t.H;var x=c.getContext('2d');
 x.fillStyle=t.bg||bg;x.fillRect(0,0,t.W,t.H);x.imageSmoothingEnabled=true;x.imageSmoothingQuality='high';
 var r=mode==='cover'?Math.max(t.W/p.w,t.H/p.h):Math.min(t.W/p.w,t.H/p.h),w=t.exact?t.W:p.w*r,h=t.exact?t.H:p.h*r;
 x.drawImage(p.s,(t.W-w)/2,(t.H-h)/2,w,h);
 var q=.9,b=await blob(c,q);while(t.max&&b.size>t.max&&q>.5){q-=.08;b=await blob(c,q)}
 var o={k:k,W:t.W,H:t.H,b:b,up:r>1.05,big:!!t.max&&b.size>t.max};c.width=c.height=0;return o}
function slug(t){return t.normalize('NFKD').replace(/[\u0300-\u036f]/g,'').toLowerCase().replace(/[^\p{L}\p{N}]+/gu,'-').replace(/^-+|-+$/g,'')}
function kb(n){return n>=1e6?(n/1e6).toFixed(2)+' MB':Math.round(n/1e3)+' KB'}
$('run').onclick=async function(){
 var ks=sets(),mode=$('mode').value,bg=$('bg').value,batch=isPro()?files:files.slice(0,FREE_LIMIT),base=slug($('base').value),used={},soft=[],bad=[],over=[],ok=0,pad=Math.max(2,String(batch.length).length);
 clear();busy=true;ready();
 for(var n=0;n<batch.length;n++){
  var f=batch[n];$('status').textContent='Working on photo '+(n+1)+' of '+batch.length+(isHeic(f)?' (HEIC can take a few seconds)':'')+'…';
  var p=null;try{p=await open(f);
   var name=base?base+'-'+String(n+1).padStart(pad,'0'):(slug(f.name.replace(/\.[^.]+$/,''))||'photo'),u=name,z=2;while(used[u])u=name+'-'+z++;used[u]=1;
   var row=document.createElement('div');row.className='row';var im=document.createElement('img');im.alt='';row.appendChild(im);
   var d=document.createElement('div'),t=document.createElement('div');t.className='n';t.textContent=f.name;d.appendChild(t);row.appendChild(d);
   var up=false;
   for(var j=0;j<ks.length;j++){var o=await make(p,ks[j],mode,bg);up=up||o.up;if(o.big)over.push(f.name);
    outputs.push({path:ks[j]+'/'+u+'.jpg',blob:o.b});var l=URL.createObjectURL(o.b);urls.push(l);if(!j)im.src=l;
    var a=document.createElement('a');a.href=l;a.download=u+'-'+ks[j]+'.jpg';a.textContent=LABEL[ks[j]];a.title=o.W+'×'+o.H+', '+kb(o.b.size);a.setAttribute('aria-label','Download '+f.name+' for '+LABEL[ks[j]]);d.appendChild(a)}
   if(up)soft.push(f.name);$('res').appendChild(row);ok++;
  }catch(e){bad.push(f.name+' ('+e.message+')')}finally{if(p)p.done()}
 }
 busy=false;ready();$('zip').disabled=!outputs.length;
 $('status').innerHTML='Done: '+ok+' photo(s) × '+ks.length+' marketplace(s) = '+outputs.length+' files.'+(!outputs.length?'':isPro()?' Download them all as one ZIP, or pick single files below.':' Download each one below, or <a href="/pricing">go Pro</a> to get every folder in one ZIP.');
 var w=[];if(bad.length)w.push('Skipped: '+bad.join('; ')+'.');if(soft.length)w.push('Enlarged for at least one marketplace, so check sharpness: '+soft.join(', ')+'.');if(over.length)w.push('Still over 1 MB for Etsy: '+over.join(', ')+'.');
 $('warns').textContent=w.join(' ')};
$('zip').onclick=async function(){if(!isPro()){location.href='/pricing';return}
 var z=new JSZip();outputs.forEach(function(o){z.file(o.path,o.blob)});$('status').textContent='Building the ZIP…';
 var b=await z.generateAsync({type:'blob',compression:'STORE'}),a=document.createElement('a');a.href=URL.createObjectURL(b);a.download=(slug($('base').value)||'shopphoto-kit')+'-all-marketplaces.zip';a.click();$('status').textContent='ZIP ready: '+outputs.length+' files, '+kb(b.size)+'.'};
})();
</script>
"""
guides["multi-marketplace-photos"]=("Resize Photos for Etsy, Amazon, Shopify and eBay at Once", "Free tool for multi-channel sellers: drop in one batch of product photos and get a correctly sized set for Etsy, Amazon, Shopify, eBay and Instagram.", "legal", MULTI)
COLLAGE = r"""
<h1>Product photo collage maker</h1>
<p class="lead">Put 2 to 9 product photos into one clean grid: show every color of a bundle, a set of prints, or front, back and detail shots in a single image. Sized for Etsy, Shopify, eBay and Instagram. Runs in your browser; your photos are never uploaded.</p>
<div class="card">
<div id="drop" class="drop" tabindex="0" role="button">Drop 2 to 9 photos here or click to choose (JPG, PNG, WebP, HEIC)</div>
<input id="file" type="file" accept="image/*,.heic,.heif" multiple hidden>
<div id="thumbs" class="th" aria-label="Photo order"></div>
<div class="controls">
<div><label for="layout">Layout</label><select id="layout"><option value="grid">Even grid</option><option value="feature">First photo large</option></select></div>
<div><label for="size">Collage size</label><select id="size"><option value="2000x2000">Square 2000×2000 (Etsy, Shopify)</option><option value="2668x2000">Landscape 4:3, 2668×2000 (Etsy)</option><option value="1600x1600">Square 1600×1600 (eBay)</option><option value="1080x1350">Portrait 1080×1350 (Instagram)</option><option value="1080x1080">Square 1080×1080 (Instagram)</option></select></div>
<div><label for="fit">Each photo</label><select id="fit"><option value="cover">Fill its box (crops edges)</option><option value="contain">Show the whole photo</option></select></div>
<div><label for="gap">Spacing</label><select id="gap"><option value="0">None</option><option value="0.01" selected>Thin</option><option value="0.025">Medium</option><option value="0.05">Wide</option></select></div>
<div><label for="bg">Background</label><select id="bg"><option value="#ffffff">White</option><option value="#f3f3ef">Light grey</option><option value="#1d1d1b">Black</option></select></div>
<div><label for="fmt">Format</label><select id="fmt"><option value="jpg">JPG, under 1 MB</option><option value="png">PNG</option></select></div>
</div>
<canvas id="pv" width="600" height="600" style="width:100%;max-width:520px;height:auto;display:none;border:1px solid var(--line);border-radius:8px;background:#fff" aria-label="Collage preview"></canvas>
<p><button id="dl" class="btn" disabled>Download collage</button></p>
<p id="status" class="note" aria-live="polite"></p>
<p id="warns" class="note warn"></p>
</div>
<p class="note">Free with no limits and no watermark. Need the same photos resized for several marketplaces? <a href="/multi-marketplace-photos">Make every marketplace's set at once</a>.</p>
<h2>Where a collage helps, and where it isn't allowed</h2>
<div class="tablewrap"><table>
<tr><th>Marketplace</th><th>Use a collage?</th></tr>
<tr><td><a href="/etsy-image-size">Etsy</a></td><td>Works well as a second or later photo, for example every color of a set. Keep the first photo a single clear shot: Etsy shows it as a small thumbnail cropped to different shapes, and a grid of small pictures is hard to read there. <a href="/etsy-thumbnail-crop">Preview the crop</a>.</td></tr>
<tr><td><a href="/amazon-image-requirements">Amazon</a></td><td>Not for the main image, which must show only the product being sold on pure white. Additional images can show variations or details.</td></tr>
<tr><td><a href="/ebay-photo-size">eBay</a></td><td>eBay's picture policy bans added borders and added text or artwork. Choose <em>Spacing: None</em> so the photos meet edge to edge, add no text, and make sure every item shown is in the listing.</td></tr>
<tr><td><a href="/shopify-image-size">Shopify</a></td><td>Your own store, so it's up to you. Use the same collage size for every product to keep collection grids even.</td></tr>
</table></div>
<h2>How to make a product collage</h2>
<ol>
<li>Add 2 to 9 photos. Use the arrows to change the order; with <em>First photo large</em> the first one gets the big spot.</li>
<li>Pick a size. Square 2000×2000 suits Etsy and Shopify; Etsy also recommends at least 2,000 px on both sides, which both Etsy options meet.</li>
<li>Choose <em>Fill its box</em> for a tidy grid, or <em>Show the whole photo</em> if cropping would cut off part of a product.</li>
<li>Download. The JPG option keeps the file under 1 MB, the size Etsy suggests for reliable uploads.</li>
</ol>
<h2>Tips</h2>
<ul>
<li>Shoot the items in the same light and on the same background so the grid looks like one set.</li>
<li>In a 9-photo square collage each box is only about 650 px wide, so shoppers can't zoom in on details. Use 4 to 6 photos when the details matter.</li>
<li>Your collage is a new image: if it goes to Amazon or eBay, the usual rules still apply. <a href="/product-photo-checker">Check it</a> before you list.</li>
</ul>
<p class="note">Rules last checked December 2026. Sources: <a href="https://www.ebay.com/help/policies/listing-policies/picture-policy?id=4370" rel="nofollow">eBay picture policy</a>; Amazon and Etsy sources are listed in each guide linked above. HEIC decoding uses heic-to and libheif (LGPL-3.0); see <a href="/vendor/LICENSES.txt">licenses</a>.</p>
<style>.th{display:flex;flex-wrap:wrap;gap:10px;margin-top:14px}.th figure{margin:0;width:112px;text-align:center;font-size:12px}.th img{width:112px;height:112px;object-fit:cover;border-radius:6px;border:1px solid var(--line);display:block;background:#f3f3ef}.th button{border:1px solid var(--line);background:#fff;border-radius:6px;padding:2px 7px;margin:4px 1px 0;cursor:pointer;font:inherit}.th button:disabled{opacity:.35;cursor:default}</style>
<script>
(function(){
var MAX=9;function $(i){return document.getElementById(i)}
var items=[],lib=null,busy=false,drop=$('drop'),input=$('file'),pv=$('pv');
drop.onclick=function(){input.click()};drop.onkeydown=function(e){if(e.key==='Enter'||e.key===' '){e.preventDefault();input.click()}};
drop.ondragover=function(e){e.preventDefault();drop.classList.add('over')};drop.ondragleave=function(){drop.classList.remove('over')};
drop.ondrop=function(e){e.preventDefault();drop.classList.remove('over');add(e.dataTransfer.files)};input.onchange=function(){add(input.files);input.value=''};
['layout','size','fit','gap','bg'].forEach(function(k){$(k).onchange=draw});
function isHeic(f){return /\.(heic|heif)$/i.test(f.name)||/heic|heif/i.test(f.type)}
function loadLib(){if(lib)return lib;lib=new Promise(function(res,rej){var t=document.createElement('script');t.src='/vendor/heic-to-1.6.7.js';t.onload=function(){res(window.HeicTo)};t.onerror=function(){lib=null;rej(new Error('Could not load the HEIC decoder'))};document.head.appendChild(t)});return lib}
function img(b){return new Promise(function(res,rej){var u=URL.createObjectURL(b),i=new Image();i.onload=function(){res({s:i,w:i.naturalWidth,h:i.naturalHeight,u:u})};i.onerror=function(){URL.revokeObjectURL(u);rej(new Error('unreadable'))};i.src=u})}
async function open(f){try{return await img(f)}catch(e){if(!isHeic(f))throw new Error('could not be opened')}
 var H=await loadLib(),b;try{b=await H({blob:f,type:'image/jpeg',quality:.95})}catch(e){throw new Error('HEIC could not be decoded')}return img(b)}
async function add(list){if(busy)return;busy=true;var fs=[].slice.call(list).filter(function(f){return f.type.indexOf('image/')===0||isHeic(f)}),bad=[],extra=0;
 for(var i=0;i<fs.length;i++){if(items.length>=MAX){extra=fs.length-i;break}$('status').textContent='Opening '+fs[i].name+'…';
  try{var p=await open(fs[i]);p.name=fs[i].name;items.push(p)}catch(e){bad.push(fs[i].name+' ('+e.message+')')}}
 busy=false;var w=[];if(bad.length)w.push('Skipped: '+bad.join('; ')+'.');if(extra)w.push('A collage holds up to '+MAX+' photos, so '+extra+' were left out.');$('warns').textContent=w.join(' ');
 thumbs();draw()}
function thumbs(){var t=$('thumbs');t.innerHTML='';items.forEach(function(p,i){var f=document.createElement('figure'),im=document.createElement('img');im.src=p.u;im.alt=p.name;f.appendChild(im);
 [['←',-1,'Move left'],['→',1,'Move right'],['×',0,'Remove']].forEach(function(b){var x=document.createElement('button');x.type='button';x.textContent=b[0];x.setAttribute('aria-label',b[2]+': '+p.name);
  x.disabled=b[1]===-1&&i===0||b[1]===1&&i===items.length-1;x.onclick=function(){if(b[1]){var j=i+b[1],s=items[i];items[i]=items[j];items[j]=s}else{URL.revokeObjectURL(p.u);items.splice(i,1)}thumbs();draw()};f.appendChild(x)});
 t.appendChild(f)})}
function grid(n,x,y,w,h,g){var r=[];if(!n)return r;var cols=1,rows=n,best=1e9;for(var cc=1;cc<=n;cc++){var rr=Math.ceil(n/cc),a=((w-g*(cc-1))/cc)/((h-g*(rr-1))/rr),sc=Math.abs(Math.log(a))+.35*(cc*rr-n);if(sc<=best+1e-9){best=sc;cols=cc;rows=rr}}
 var k=0;for(var i=0;i<rows;i++){var inRow=Math.min(cols,n-k);if(i===rows-1)inRow=n-k;var rh=(h-g*(rows-1))/rows,cw=(w-g*(inRow-1))/inRow;
  for(var j=0;j<inRow;j++){r.push({x:x+j*(cw+g),y:y+i*(rh+g),w:cw,h:rh});k++}}return r}
function layout(n,W,H,g,mode){var m=g,x=m,y=m,w=W-2*m,h=H-2*m;if(n<1)return [];
 if(mode==='feature'&&n>=3){if(w>=h){var fw=(w-g)*.62;return [{x:x,y:y,w:fw,h:h}].concat(grid(n-1,x+fw+g,y,w-fw-g,h,g))}
  var fh=(h-g)*.62;return [{x:x,y:y,w:w,h:fh}].concat(grid(n-1,x,y+fh+g,w,h-fh-g,g))}
 return grid(n,x,y,w,h,g)}
function render(c,W,H){var x=c.getContext('2d'),gap=Math.round(Math.min(W,H)*parseFloat($('gap').value)),fit=$('fit').value,bg=$('bg').value;
 x.fillStyle=bg;x.fillRect(0,0,W,H);x.imageSmoothingEnabled=true;x.imageSmoothingQuality='high';
 var rs=layout(items.length,W,H,gap,$('layout').value),small=[];
 rs.forEach(function(b,i){var p=items[i],r=fit==='cover'?Math.max(b.w/p.w,b.h/p.h):Math.min(b.w/p.w,b.h/p.h),dw=p.w*r,dh=p.h*r;
  if(r>1.05)small.push(p.name);
  x.save();x.beginPath();x.rect(Math.round(b.x),Math.round(b.y),Math.round(b.w),Math.round(b.h));x.clip();x.drawImage(p.s,b.x+(b.w-dw)/2,b.y+(b.h-dh)/2,dw,dh);x.restore()});
 return {small:small,minBox:rs.reduce(function(a,b){return Math.min(a,b.w,b.h)},1e9)}}
function dims(){var s=$('size').value.split('x');return [+s[0],+s[1]]}
function draw(){var n=items.length;$('dl').disabled=n<2;if(!n){pv.style.display='none';$('status').textContent='';return}
 var d=dims(),k=600/Math.max(d[0],d[1]);pv.width=Math.round(d[0]*k);pv.height=Math.round(d[1]*k);pv.style.display='block';render(pv,pv.width,pv.height);
 var full=layout(n,d[0],d[1],Math.round(Math.min(d[0],d[1])*parseFloat($('gap').value)),$('layout').value),mb=Math.round(full.reduce(function(a,b){return Math.min(a,b.w,b.h)},1e9));
 $('status').textContent=n<2?'Add at least one more photo to make a collage.':n+' photos. Smallest box: about '+mb+' px.'+($('layout').value==='feature'&&n<3?' "First photo large" needs 3 or more photos, so this is an even grid.':'')}
function blob(c,t,q){return new Promise(function(r){c.toBlob(r,t,q)})}
$('dl').onclick=async function(){if(items.length<2)return;var d=dims(),c=document.createElement('canvas');c.width=d[0];c.height=d[1];var info=render(c,d[0],d[1]),png=$('fmt').value==='png',b,q=.92;
 if(png)b=await blob(c,'image/png');else{b=await blob(c,'image/jpeg',q);while(b.size>1e6&&q>.5){q-=.07;b=await blob(c,'image/jpeg',q)}}
 c.width=c.height=0;var a=document.createElement('a');a.href=URL.createObjectURL(b);a.download='product-collage-'+d[0]+'x'+d[1]+(png?'.png':'.jpg');a.click();
 var sz=b.size>=1e6?(b.size/1e6).toFixed(2)+' MB':Math.round(b.size/1e3)+' KB';$('status').textContent='Downloaded '+d[0]+'×'+d[1]+', '+sz+'.';
 $('warns').textContent=info.small.length?'Enlarged to fill their boxes, so check sharpness: '+info.small.join(', ')+'.':''};
})();
</script>
"""
guides["product-photo-collage"]=("Product Photo Collage Maker (Free, No Upload)", "Free collage maker for sellers: put 2 to 9 product photos in one grid sized for Etsy, Shopify, eBay or Instagram, with the rules on where collages are allowed. Runs in your browser.", "legal", COLLAGE)
BANNER = r"""
<h1>Etsy banner size and shop icon maker</h1>
<p class="lead">Crop any photo or design to Etsy's shop banner, mini banner, shop icon, profile photo or receipt banner size, add your shop name if you like, and download a JPG under 1 MB. Free, no sign-up, and your image never leaves your browser.</p>
<h2>Etsy shop image sizes (2026)</h2>
<div class="tablewrap"><table>
<tr><th>Image</th><th>Etsy's minimum</th><th>Etsy's recommended size</th><th>This tool makes</th></tr>
<tr><td>Big shop banner</td><td>1200 × 300 px</td><td>1600 × 400 px</td><td>1600 × 400</td></tr>
<tr><td>Mini shop banner</td><td>1200 × 160 px</td><td>1600 × 213 px</td><td>1600 × 213</td></tr>
<tr><td>Shop icon (logo)</td><td>–</td><td>500 × 500 px</td><td>500 × 500</td></tr>
<tr><td>Profile photo</td><td>–</td><td>400 × 400 px</td><td>400 × 400</td></tr>
<tr><td>Order receipt banner</td><td>760 × 100 px</td><td>–</td><td>1520 × 200 (twice the minimum, same shape)</td></tr>
<tr><td>Carousel banner (Etsy Plus only)</td><td>–</td><td>1200 × 300 px</td><td>1200 × 300</td></tr>
</table></div>
<p class="note">All Etsy shop images must be .jpg, .gif, .png, .svg or .heic. Etsy doesn't support transparent PNGs or animated GIFs, and says images over 1 MB may not finish uploading. This tool always fills transparent areas and keeps JPGs under 1 MB.</p>
<div class="card">
<div id="drop" class="drop" tabindex="0" role="button">Drop an image here or click to choose (JPG, PNG, WebP, HEIC)</div>
<input id="file" type="file" accept="image/*,.heic,.heif" hidden>
<div class="controls">
<div><label for="kind">Make</label><select id="kind">
<option value="big">Big shop banner, 1600×400</option><option value="mini">Mini shop banner, 1600×213</option><option value="icon">Shop icon, 500×500</option><option value="profile">Profile photo, 400×400</option><option value="receipt">Order receipt banner, 1520×200</option><option value="carousel">Carousel banner (Etsy Plus), 1200×300</option></select></div>
<div><label for="mode">Image</label><select id="mode"><option value="cover">Fill and crop (drag to move)</option><option value="contain">Fit whole image on a background</option></select></div>
<div><label for="zoom">Zoom</label><input id="zoom" type="range" min="1" max="4" step="0.01" value="1" style="width:100%"></div>
<div><label for="bg">Background</label><input id="bg" type="color" value="#ffffff" style="width:100%;height:40px;border:1px solid var(--line);border-radius:8px;background:#fff"></div>
<div><label for="name">Shop name (optional)</label><input id="name" type="text" maxlength="60" placeholder="e.g. Willow &amp; Thread"></div>
<div><label for="tag">Tagline (optional)</label><input id="tag" type="text" maxlength="90" placeholder="e.g. Hand-dyed yarn from Vermont"></div>
<div><label for="tc">Text color</label><input id="tc" type="color" value="#1d1d1b" style="width:100%;height:40px;border:1px solid var(--line);border-radius:8px;background:#fff"></div>
<div><label for="font">Font</label><select id="font"><option value="Georgia, 'Times New Roman', serif">Serif</option><option value="'Helvetica Neue', Arial, sans-serif">Sans serif</option></select></div>
<div><label for="tpos">Text position</label><select id="tpos"><option value="c">Center</option><option value="l">Left</option></select></div>
<div><label for="fmt">Format</label><select id="fmt"><option value="jpg">JPG, under 1 MB</option><option value="png">PNG (no transparency)</option></select></div>
</div>
<p><label style="display:inline;font-weight:normal"><input id="guide" type="checkbox" checked> Show a center guide (preview only)</label></p>
<canvas id="pv" width="800" height="200" style="width:100%;height:auto;display:none;border:1px solid var(--line);border-radius:8px;background:#fff;touch-action:none;cursor:grab" aria-label="Banner preview: drag to move the image"></canvas>
<p><button id="dl" class="btn" disabled>Download</button></p>
<p id="status" class="note" aria-live="polite"></p>
<p id="warns" class="note warn"></p>
</div>
<p class="note">Free with no limits and no watermark. Selling the same products on several marketplaces? <a href="/multi-marketplace-photos">Make every marketplace's photo set at once</a>.</p>
<h2>How to make an Etsy banner</h2>
<ol>
<li>Pick a wide photo: your workspace, a flat lay of products, or a texture such as fabric or wood. A big banner is four times wider than it is tall, so portrait photos lose most of their height.</li>
<li>Choose <em>Big shop banner</em> (or <em>Mini</em> for a slimmer strip), then drag the preview and use the zoom slider to frame it.</li>
<li>Add your shop name and a short tagline if the banner should say who you are. Keep it short; the banner is often seen small on phones.</li>
<li>Download and upload it in Etsy under <em>Shop Manager → Settings → Info &amp; Appearance</em>.</li>
</ol>
<h2>Tips</h2>
<ul>
<li>The dashed center guide covers the middle 75% of a banner. Etsy doesn't publish a safe zone, so keeping text and key products inside it is simply a cautious margin for different screen widths.</li>
<li>For the shop icon, a simple logo or a single product on a plain background reads best at small sizes. Keep it centered with some space around it.</li>
<li>Your profile photo is the shop owner's picture on the About section; a friendly photo of you (or your hands at work) builds trust.</li>
<li>If the warning says your image was enlarged, the result may look soft. Use a larger original if you have one.</li>
</ul>
<p class="note">Sizes last checked December 2026 against Etsy's help article <a href="https://help.etsy.com/hc/en-us/articles/115015663347-Requirements-and-Best-Practices-for-Images-in-Your-Etsy-Shop" rel="nofollow">Requirements and Best Practices for Images in Your Etsy Shop</a> and <a href="https://help.etsy.com/hc/en-us/articles/115015663247-How-to-Customize-Your-Shop-s-Appearance" rel="nofollow">How to Customize Your Shop's Appearance</a>. For listing photos, see the <a href="/etsy-image-size">Etsy listing photo size guide</a>. HEIC decoding uses heic-to and libheif (LGPL-3.0); see <a href="/vendor/LICENSES.txt">licenses</a>.</p>
<script>
(function(){
function $(i){return document.getElementById(i)}
var K={big:[1600,400,1200,300,'etsy-big-banner'],mini:[1600,213,1200,160,'etsy-mini-banner'],icon:[500,500,0,0,'etsy-shop-icon'],profile:[400,400,0,0,'etsy-profile-photo'],receipt:[1520,200,760,100,'etsy-receipt-banner'],carousel:[1200,300,0,0,'etsy-carousel-banner']};
var P=null,cx=0,cy=0,lib=null,pv=$('pv'),drop=$('drop'),input=$('file');
drop.onclick=function(){input.click()};drop.onkeydown=function(e){if(e.key==='Enter'||e.key===' '){e.preventDefault();input.click()}};
drop.ondragover=function(e){e.preventDefault();drop.classList.add('over')};drop.ondragleave=function(){drop.classList.remove('over')};
drop.ondrop=function(e){e.preventDefault();drop.classList.remove('over');if(e.dataTransfer.files[0])load(e.dataTransfer.files[0])};input.onchange=function(){if(input.files[0])load(input.files[0]);input.value=''};
['kind','mode','bg','tc','font','tpos','guide'].forEach(function(k){$(k).onchange=draw});['zoom','name','tag','bg','tc'].forEach(function(k){$(k).oninput=draw});
function isHeic(f){return /\.(heic|heif)$/i.test(f.name)||/heic|heif/i.test(f.type)}
function loadLib(){if(lib)return lib;lib=new Promise(function(res,rej){var t=document.createElement('script');t.src='/vendor/heic-to-1.6.7.js';t.onload=function(){res(window.HeicTo)};t.onerror=function(){lib=null;rej(new Error('Could not load the HEIC decoder'))};document.head.appendChild(t)});return lib}
function img(b){return new Promise(function(res,rej){var u=URL.createObjectURL(b),i=new Image();i.onload=function(){res({s:i,w:i.naturalWidth,h:i.naturalHeight,u:u})};i.onerror=function(){URL.revokeObjectURL(u);rej(new Error('unreadable'))};i.src=u})}
async function open(f){try{return await img(f)}catch(e){if(!isHeic(f))throw new Error('This file could not be opened as an image.')}
 var H=await loadLib(),b;try{b=await H({blob:f,type:'image/jpeg',quality:.95})}catch(e){throw new Error('This HEIC file could not be decoded.')}return img(b)}
async function load(f){$('warns').textContent='';$('status').textContent='Opening '+f.name+'…';
 try{var p=await open(f)}catch(e){$('status').textContent='';$('warns').textContent=e.message;return}
 if(P)URL.revokeObjectURL(P.u);P=p;P.name=f.name;cx=p.w/2;cy=p.h/2;$('zoom').value=1;$('dl').disabled=false;draw()}
function dims(){return K[$('kind').value]}
function geo(W,H){var z=parseFloat($('zoom').value),cover=$('mode').value==='cover',s=(cover?Math.max(W/P.w,H/P.h):Math.min(W/P.w,H/P.h))*z,vw=W/s,vh=H/s;
 if(vw>=P.w)cx=P.w/2;else cx=Math.min(Math.max(cx,vw/2),P.w-vw/2);if(vh>=P.h)cy=P.h/2;else cy=Math.min(Math.max(cy,vh/2),P.h-vh/2);return s}
function fitText(x,t,font,px,maxW){var s=px;x.font='600 '+s+'px '+font;while(s>8&&x.measureText(t).width>maxW){s-=1;x.font='600 '+s+'px '+font}return s}
function render(c,W,H,preview){var x=c.getContext('2d'),s=geo(W,H);x.fillStyle=$('bg').value;x.fillRect(0,0,W,H);x.imageSmoothingEnabled=true;x.imageSmoothingQuality='high';
 x.drawImage(P.s,W/2-cx*s,H/2-cy*s,P.w*s,P.h*s);
 var n=$('name').value.trim(),t=$('tag').value.trim(),font=$('font').value,left=$('tpos').value==='l',pad=W*.06,maxW=W-2*pad,sq=W===H;
 if(n||t){var ns=n?fitText(x,n,font,H*(sq?.14:(t?.30:.38)),maxW):0,ts=t?fitText(x,t,font,H*(sq?.07:.14),maxW):0,gap=n&&t?H*.05:0,tot=ns+gap+ts,y=(H-tot)/2;
  x.fillStyle=$('tc').value;x.textAlign=left?'left':'center';x.textBaseline='top';var tx=left?pad:W/2;
  if(n){x.font='600 '+ns+'px '+font;x.fillText(n,tx,y)}if(t){x.font='400 '+ts+'px '+font;x.fillText(t,tx,y+ns+gap)}}
 if(preview&&$('guide').checked){x.save();x.setLineDash([6,5]);x.lineWidth=1.5;x.strokeStyle='rgba(31,111,92,.9)';
  if(sq){x.beginPath();x.arc(W/2,H/2,W*.45,0,Math.PI*2);x.stroke()}else x.strokeRect(W*.125,1,W*.75,H-2);x.restore()}
 return s}
function draw(){var d=dims();$('zoom').disabled=!P;if(!P){pv.style.display='none';return}
 var k=Math.min(800/d[0],500/d[1]);pv.width=Math.round(d[0]*k);pv.height=Math.round(d[1]*k);pv.style.display='block';pv.style.maxWidth=pv.width+'px';
 render(pv,pv.width,pv.height,true);var s=geo(d[0],d[1]),w=[];
 if(s>1.05)w.push('Your image is enlarged '+s.toFixed(1)+'× to fill '+d[0]+'×'+d[1]+', so it may look soft. A larger original will be sharper.');
 if($('mode').value==='cover'&&$('zoom').value==1&&P.w/P.h<d[0]/d[1]*.5)w.push('This photo is far less wide than a banner, so much of its height is cropped. Drag to choose the part to keep.');
 $('warns').textContent=w.join(' ');$('status').textContent=P.name+': '+P.w+'×'+P.h+' → '+d[0]+'×'+d[1]+'.'+($('mode').value==='cover'?' Drag the preview to move the image.':'')}
var drag=null;
pv.onpointerdown=function(e){if(!P||$('mode').value!=='cover')return;drag={x:e.clientX,y:e.clientY,cx:cx,cy:cy};pv.setPointerCapture(e.pointerId);pv.style.cursor='grabbing'};
pv.onpointermove=function(e){if(!drag)return;var d=dims(),s=geo(d[0],d[1]),r=d[0]/pv.getBoundingClientRect().width;cx=drag.cx-(e.clientX-drag.x)*r/s;cy=drag.cy-(e.clientY-drag.y)*r/s;draw()};
pv.onpointerup=pv.onpointercancel=function(){drag=null;pv.style.cursor='grab'};
function blob(c,t,q){return new Promise(function(r){c.toBlob(r,t,q)})}
$('dl').onclick=async function(){if(!P)return;var d=dims(),c=document.createElement('canvas');c.width=d[0];c.height=d[1];render(c,d[0],d[1],false);var png=$('fmt').value==='png',b,q=.92;
 if(png)b=await blob(c,'image/png');else{b=await blob(c,'image/jpeg',q);while(b.size>1e6&&q>.5){q-=.07;b=await blob(c,'image/jpeg',q)}}
 c.width=c.height=0;var a=document.createElement('a');a.href=URL.createObjectURL(b);a.download=d[4]+'-'+d[0]+'x'+d[1]+(png?'.png':'.jpg');a.click();
 var sz=b.size>=1e6?(b.size/1e6).toFixed(2)+' MB':Math.round(b.size/1e3)+' KB';$('status').textContent='Downloaded '+a.download+' ('+sz+').'+(png&&b.size>1e6?' Over 1 MB: Etsy says large files may not finish uploading, so the JPG option is safer.':'')};
draw();
})();
</script>
"""
guides["etsy-banner-size"]=("Etsy Banner Size & Shop Icon Maker (2026)", "Etsy shop banner size is 1600×400 (minimum 1200×300); mini banner 1600×213, shop icon 500×500. Free maker: crop, add your shop name and download a JPG under 1 MB. No upload.", "legal", BANNER)
WBCHECK = r"""
<h1>Amazon white background checker</h1>
<p class="lead">Is your main image background really pure white (RGB 255, 255, 255)? Drop in your photos to see every off-white pixel highlighted, how much of the frame the product fills, and whether it touches the edge. Free, any number of photos, and nothing is uploaded.</p>
<div class="card">
<div id="drop" class="drop" tabindex="0" role="button">Drop main images here or click to choose (JPG, PNG, WebP)</div>
<input id="file" type="file" accept="image/*,.heic,.heif" multiple hidden>
<div class="controls">
<div><label for="tol">Count as background if lighter than</label><select id="tol"><option value="235">RGB 235 (recommended)</option><option value="245">RGB 245 (strict: light shadows count as product)</option><option value="220">RGB 220 (loose: grey shadows count as background)</option></select></div>
</div>
<p id="sum" class="note" aria-live="polite"></p>
<div id="res"></div>
<p id="fix" hidden></p>
<p><button id="csv" class="btn secondary" hidden>Download results (CSV)</button></p>
</div>
<p class="note">Pink in the preview marks background pixels that are not exactly 255, 255, 255. The dashed box is the product's outline as detected here. Results are a guide: Amazon doesn't publish how strictly it measures, so a photo that passes here can still be flagged, and the other main-image rules (no text, logos, props or watermarks) are for you to check.</p>
<h2>What it checks</h2>
<div class="tablewrap"><table>
<tr><th>Check</th><th>Passes when</th><th>Why</th></tr>
<tr><td>Pure white background</td><td>At least 99.9% of the background is exactly 255, 255, 255</td><td>Amazon requires a pure white background on the main image. A backdrop that looks white to you is often 240–250 grey, which shows as a grey box on Amazon's white page.</td></tr>
<tr><td>Product fills the frame</td><td>The product's longer side covers 85% or more of the image</td><td>Amazon asks for the product to fill most of the frame; sellers commonly aim for about 85%. Small products in big white space look tiny in search results.</td></tr>
<tr><td>Whole product in frame</td><td>The product doesn't touch any edge</td><td>The main image should show the entire product. A product touching the edge is usually cut off (or the backdrop isn't white at that edge).</td></tr>
<tr><td>Transparency</td><td>No transparent pixels</td><td>A transparent PNG has no white background of its own.</td></tr>
<tr><td>Size and format</td><td>Longest side over 1,000 px (and 10,000 px at most); JPEG, PNG, GIF or TIFF</td><td>Over 1,000 px enables zoom; Amazon doesn't accept HEIC, WebP or AVIF files.</td></tr>
</table></div>
<h2>Fixing what it finds</h2>
<ul>
<li><strong>Off-white background, too much empty space or a transparent PNG:</strong> the <a href="/square-white-background">square white background tool</a> washes a near-white backdrop to pure white, trims the borders and centers the product at 85% of a square. It doesn't cut out busy or coloured backgrounds; those need a background remover or a reshoot on white.</li>
<li><strong>Product touching the edge:</strong> reshoot with more space around the product, or pad it with the <a href="/?preset=amazon">Amazon resizer</a> using <em>Fit</em> and a white background.</li>
<li><strong>Wrong format or too small:</strong> convert HEIC with <a href="/heic-to-jpg">HEIC to JPG</a>; resize with the <a href="/?preset=amazon">Amazon preset</a> (2000 × 2000).</li>
</ul>
<h2>How it works</h2>
<p>Starting from the four edges, the checker follows every connected pixel lighter than the threshold you pick; that is treated as the background, and everything else as the product (including its shadow, if the shadow is darker than the threshold). A band of about 16 px (more on very large photos) right around the product is left out of the pure-white count, because the soft edge of any photo and JPEG compression always leave a few light-grey pixels there. Very large photos are analysed at up to 16 megapixels. Everything runs in your browser.</p>
<p class="note">Rules last checked December 2026 against Amazon Seller Central's <a href="https://sellercentral.amazon.com/gp/help/external/G1881" rel="nofollow">product image requirements</a>. Full summary: <a href="/amazon-image-requirements">Amazon image requirements guide</a>.</p>
<script>
(function(){
function $(i){return document.getElementById(i)}
var items=[],busy=false,drop=$('drop'),input=$('file'),MAXPX=16e6;
drop.onclick=function(){input.click()};drop.onkeydown=function(e){if(e.key==='Enter'||e.key===' '){e.preventDefault();input.click()}};
drop.ondragover=function(e){e.preventDefault();drop.classList.add('over')};drop.ondragleave=function(){drop.classList.remove('over')};
drop.ondrop=function(e){e.preventDefault();drop.classList.remove('over');add(e.dataTransfer.files)};input.onchange=function(){add(input.files);input.value=''};
$('tol').onchange=function(){rerun()};
function isHeic(f){return /\.(heic|heif)$/i.test(f.name)||/heic|heif/i.test(f.type)}
function esc(x){return String(x).replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
function img(b){return new Promise(function(res,rej){var u=URL.createObjectURL(b),i=new Image();i.onload=function(){res({s:i,w:i.naturalWidth,h:i.naturalHeight,u:u})};i.onerror=function(){URL.revokeObjectURL(u);rej(new Error('unreadable'))};i.src=u})}
function tick(){return new Promise(function(r){setTimeout(r,0)})}
function fmtOf(f){var n=f.name.toLowerCase(),t=f.type;if(isHeic(f))return 'HEIC';if(/jpe?g$/.test(n)||t==='image/jpeg')return 'JPEG';if(/png$/.test(n)||t==='image/png')return 'PNG';if(/gif$/.test(n)||t==='image/gif')return 'GIF';if(/tiff?$/.test(n)||t==='image/tiff')return 'TIFF';if(/webp$/.test(n)||t==='image/webp')return 'WebP';if(/avif$/.test(n)||t==='image/avif')return 'AVIF';return (t.split('/')[1]||'?').toUpperCase()}
async function add(list){if(busy)return;busy=true;var fs=[].slice.call(list).filter(function(f){return f.type.indexOf('image/')===0||isHeic(f)});
 for(var i=0;i<fs.length;i++){var f=fs[i],it={n:f.name,fmt:fmtOf(f),b:f.size};$('sum').textContent='Checking '+(i+1)+' of '+fs.length+': '+f.name+'…';await tick();
  if(it.fmt==='HEIC'){it.err='HEIC: Amazon doesn\'t accept HEIC files. Convert it to JPG first.';items.push(it);continue}
  try{it.p=await img(f);it.r=analyse(it.p)}catch(e){it.err='Could not be opened as an image.'}
  items.push(it)}
 busy=false;show()}
async function rerun(){if(busy||!items.length)return;busy=true;$('sum').textContent='Re-checking…';await tick();items.forEach(function(it){if(it.p)it.r=analyse(it.p)});busy=false;show()}
function analyse(p){
 var k=Math.min(1,Math.sqrt(MAXPX/(p.w*p.h))),w=Math.max(1,Math.round(p.w*k)),h=Math.max(1,Math.round(p.h*k)),c=document.createElement('canvas');c.width=w;c.height=h;
 var x=c.getContext('2d',{willReadFrequently:true});x.imageSmoothingEnabled=true;x.imageSmoothingQuality='high';x.drawImage(p.s,0,0,w,h);
 var d=x.getImageData(0,0,w,h).data;c.width=c.height=0;
 var T=+$('tol').value,n=w*h,bg=new Uint8Array(n),q=new Int32Array(n),qh=0,qt=0,trans=0,i,j;
 function near(o){var a=o*4;return d[a+3]===255&&d[a]>=T&&d[a+1]>=T&&d[a+2]>=T}
 for(i=0;i<n;i++)if(d[i*4+3]<255)trans++;
 var border=0,borderNear=0;
 function seed(o){border++;if(near(o)){borderNear++;if(!bg[o]){bg[o]=1;q[qt++]=o}}}
 for(i=0;i<w;i++){seed(i);if(h>1)seed((h-1)*w+i)}for(j=1;j<h-1;j++){seed(j*w);if(w>1)seed(j*w+w-1)}
 while(qh<qt){var o=q[qh++],px=o%w,py=(o-px)/w;
  if(px>0&&!bg[o-1]&&near(o-1)){bg[o-1]=1;q[qt++]=o-1}if(px<w-1&&!bg[o+1]&&near(o+1)){bg[o+1]=1;q[qt++]=o+1}
  if(py>0&&!bg[o-w]&&near(o-w)){bg[o-w]=1;q[qt++]=o-w}if(py<h-1&&!bg[o+w]&&near(o+w)){bg[o+w]=1;q[qt++]=o+w}}
 var minx=w,miny=h,maxx=-1,maxy=-1;for(j=0;j<h;j++)for(i=0;i<w;i++)if(!bg[j*w+i]){if(i<minx)minx=i;if(i>maxx)maxx=i;if(j<miny)miny=j;if(j>maxy)maxy=j}
 // band around the product left out of the pure-white count
 var R=Math.max(16,Math.round(Math.max(w,h)/125)),hz=new Uint8Array(n),band=new Uint8Array(n);
 for(j=0;j<h;j++){var last=-1e9,row=j*w;for(i=0;i<w;i++){if(!bg[row+i])last=i;if(i-last<=R)hz[row+i]=1}last=1e9;for(i=w-1;i>=0;i--){if(!bg[row+i])last=i;if(last-i<=R)hz[row+i]=1}}
 for(i=0;i<w;i++){var lst=-1e9;for(j=0;j<h;j++){if(hz[j*w+i])lst=j;if(j-lst<=R)band[j*w+i]=1}lst=1e9;for(j=h-1;j>=0;j--){if(hz[j*w+i])lst=j;if(lst-j<=R)band[j*w+i]=1}}
 hz=null;
 var core=0,pure=0,darkest=255,tw=Math.max(1,Math.round(w*Math.min(1,520/Math.max(w,h)))),th=Math.max(1,Math.round(h*Math.min(1,520/Math.max(w,h)))),mark=new Uint8Array(tw*th),sx=tw/w,sy=th/h;
 for(o=0;o<n;o++){if(!bg[o]||band[o])continue;core++;var a=o*4;if(d[a]===255&&d[a+1]===255&&d[a+2]===255)pure++;else{var m=Math.min(d[a],d[a+1],d[a+2]);if(m<darkest)darkest=m;var ox=o%w;mark[Math.floor((o-ox)/w*sy)*tw+Math.floor(ox*sx)]=1}}
 for(o=0;o<n;o++)if(d[o*4+3]<255){var tx=o%w;mark[Math.floor((o-tx)/w*sy)*tw+Math.floor(tx*sx)]=2}
 var prod=maxx>=0,fw=prod?(maxx-minx+1)/w:0,fh=prod?(maxy-miny+1)/h:0;
 return {w:w,h:h,k:k,tw:tw,th:th,mark:mark,trans:trans,n:n,borderShare:borderNear/border,core:core,pure:pure,darkest:darkest,prod:prod,box:prod?[minx,miny,maxx,maxy]:null,fill:Math.max(fw,fh),fw:fw,fh:fh,
  touch:prod&&(minx===0||miny===0||maxx===w-1||maxy===h-1)}}
function verdict(it){var r=it.r,o=[],P=it.p;
 if(it.fmt!=='JPEG'&&it.fmt!=='PNG'&&it.fmt!=='GIF'&&it.fmt!=='TIFF')o.push(['bad',it.fmt+': Amazon accepts JPEG, PNG, GIF (not animated) or TIFF']);
 var M=Math.max(P.w,P.h);if(M<500)o.push(['bad','Longest side under 500 px: Amazon rejects it']);else if(M<=1000)o.push(['warn','Longest side '+M+' px: over 1,000 px enables zoom']);if(M>10000)o.push(['bad','Over 10,000 px: too large']);
 if(r.trans>r.n*.001)o.push(['bad','Transparent background ('+Math.round(r.trans/r.n*100)+'% of pixels): fill it with white']);
 if(!r.prod){o.push(['bad','No product found: the whole image is light background']);return o}
 if(r.borderShare<.5){o.push(['bad','Background isn\'t white: only '+Math.round(r.borderShare*100)+'% of the image edge is near white']);return o}
 var pct=r.core?r.pure/r.core*100:0,ps=r.pure===r.core?'100':pct>=99.95?pct.toFixed(2):pct>=99?pct.toFixed(1):Math.floor(pct);
 if(!r.core)o.push(['warn','Almost no background left to measure']);
 else if(pct>=99.9)o.push(['ok','Background '+ps+'% pure white']);
 else if(pct>=98)o.push(['warn','Background '+ps+'% pure white: a few off-white pixels (darkest RGB '+r.darkest+')']);
 else o.push(['bad','Background only '+ps+'% pure white (darkest RGB '+r.darkest+'): not pure white']);
 var f=Math.round(r.fill*100);if(f>=85)o.push(['ok','Product fills '+f+'% of the frame']);else o.push(['warn','Product fills '+f+'% of the frame: aim for 85%+']);
 if(r.touch)o.push(['warn','Product touches the edge: make sure none of it is cut off']);
 if(r.borderShare<.98&&!r.touch)o.push(['warn','Part of the image edge isn\'t near white']);
 return o}
function preview(it){var r=it.r,c=document.createElement('canvas');c.width=r.tw;c.height=r.th;c.style.cssText='width:100%;max-width:'+r.tw+'px;height:auto;border:1px solid var(--line);border-radius:8px;background:repeating-conic-gradient(#ddd 0 25%,#fff 0 50%) 0 0/16px 16px';
 var x=c.getContext('2d');x.imageSmoothingQuality='high';x.drawImage(it.p.s,0,0,r.tw,r.th);var id=x.getImageData(0,0,r.tw,r.th),dd=id.data;
 for(var i=0;i<r.mark.length;i++){if(r.mark[i]===1){dd[i*4]=255;dd[i*4+1]=0;dd[i*4+2]=170;dd[i*4+3]=255}else if(r.mark[i]===2){dd[i*4]=255;dd[i*4+1]=150;dd[i*4+2]=210;dd[i*4+3]=255}}
 x.putImageData(id,0,0);if(r.box){var s=r.tw/r.w;x.setLineDash([5,4]);x.lineWidth=1.5;x.strokeStyle='#1f6f5c';x.strokeRect(r.box[0]*s+.5,r.box[1]*s+.5,(r.box[2]-r.box[0]+1)*s-1,(r.box[3]-r.box[1]+1)*s-1)}
 return c}
var rows=[];
function show(){var res=$('res');res.innerHTML='';rows=[];var pass=0,fail=0,needBg=false,needFmt=false,needSize=false;
 items.forEach(function(it){var box=document.createElement('div');box.className='card';box.style.margin='12px 0';var hd='<strong>'+esc(it.n)+'</strong>';
  if(it.err){box.innerHTML=hd+'<p class="warn" style="color:#b42318">'+esc(it.err)+'</p>';if(it.fmt==='HEIC')needFmt=true;fail++;rows.push([it.n,'','','','','','',it.err]);res.appendChild(box);return}
  var o=verdict(it),worst=o.some(function(v){return v[0]==='bad'})?'bad':o.some(function(v){return v[0]==='warn'})?'warn':'ok';if(worst==='ok')pass++;else fail++;
  o.forEach(function(v){if(/background|Transparent|fills/.test(v[1])&&v[0]!=='ok')needBg=true;if(/Amazon accepts/.test(v[1]))needFmt=true;if(/px/.test(v[1])&&v[0]!=='ok')needSize=true});
  var r=it.r,head=hd+' <span class="note">'+it.p.w+' × '+it.p.h+' · '+it.fmt+(r.k<1?' · analysed at '+r.w+' × '+r.h:'')+'</span>';
  box.innerHTML=head+'<p style="font-weight:600;color:'+(worst==='ok'?'var(--accent)':worst==='warn'?'var(--warn)':'#b42318')+'">'+(worst==='ok'?'✓ Looks good for an Amazon main image':worst==='warn'?'Check the warnings below':'Needs fixing')+'</p><ul>'+o.map(function(v){return '<li style="color:'+(v[0]==='ok'?'var(--accent)':v[0]==='warn'?'var(--warn)':'#b42318')+'">'+esc(v[1])+'</li>'}).join('')+'</ul>';
  box.appendChild(preview(it));res.appendChild(box);
  rows.push([it.n,it.p.w+'x'+it.p.h,it.fmt,r.core?(r.pure/r.core*100).toFixed(2):'',r.prod&&r.borderShare>=.5?r.darkest:'',r.prod&&r.borderShare>=.5?Math.round(r.fill*100):'',r.prod&&r.borderShare>=.5?(r.touch?'yes':'no'):'',o.filter(function(v){return v[0]!=='ok'}).map(function(v){return v[1]}).join('; ')||'OK'])});
 $('sum').textContent=items.length+' photo(s) checked: '+pass+' look good, '+fail+' need a look.';
 var f=[];if(needBg)f.push('<a class="btn" href="/square-white-background">Make the background pure white</a>');if(needFmt)f.push('<a class="btn secondary" href="/heic-to-jpg">Convert to JPG</a>');if(needSize)f.push('<a class="btn secondary" href="/?preset=amazon">Resize for Amazon</a>');
 $('fix').innerHTML=f.join(' ');$('fix').hidden=!f.length;$('csv').hidden=!rows.length}
$('csv').onclick=function(){var h=[['file','pixels','format','background_pure_white_percent','darkest_background_rgb','product_fill_percent','touches_edge','issues']].concat(rows);
 var s=h.map(function(r){return r.map(function(v){v=String(v);return /[",\n]/.test(v)?'"'+v.replace(/"/g,'""')+'"':v}).join(',')}).join('\n');
 var a=document.createElement('a');a.href=URL.createObjectURL(new Blob([s],{type:'text/csv'}));a.download='white-background-check.csv';a.click()};
})();
</script>
"""
guides["amazon-white-background-checker"]=("Amazon White Background Checker (RGB 255 Test)", "Free checker: is your Amazon main image background pure white (255, 255, 255)? See off-white pixels highlighted, how much of the frame the product fills and if it touches the edge. No upload.", "legal", WBCHECK)
ETITLE = r"""
<h1>Etsy title generator</h1>
<p class="lead">Build a clear Etsy listing title from your item and its key details, following Etsy's own 2025 advice: name the item first, keep it under about 15 words, no repeated words, no "perfect" or "free shipping". Or paste a title you already have to check it. Free, no AI, nothing you type leaves your browser.</p>
<div class="card">
<h2 style="margin-top:0">1. Describe your item</h2>
<label for="item">What is it? Use the words a shopper would search for</label>
<input id="item" type="text" value="Personalized Leather Dog Collar" autocomplete="off">
<label for="details">Most important details, in order of importance (one per line or separated by commas): material, color, size, key feature</label>
<textarea id="details" rows="3" style="width:100%;padding:10px;border:1px solid var(--line);border-radius:8px;font:inherit">Brass Name Plate
Adjustable, Small to XL</textarea>
<label for="occ">Occasion or recipient (optional)</label>
<input id="occ" type="text" value="Gift for Dog Lovers" autocomplete="off">
<label style="font-weight:normal"><input id="ess" type="checkbox"> This occasion is essential to what the item is (e.g. a Christmas ornament, a wedding guest book)</label>
<div style="display:flex;gap:12px;flex-wrap:wrap">
<div><label for="sep">Separate parts with</label><select id="sep"><option value=", ">commas</option><option value=" - ">dashes</option><option value=" | ">vertical bars</option></select></div>
<div><label for="case">Capitalization</label><select id="case"><option value="title">Title Case</option><option value="keep">Keep as typed</option></select></div>
</div>
<h2>2. Your title</h2>
<label for="title">Edit it here, or paste an existing title to check it</label>
<textarea id="title" rows="3" style="width:100%;padding:10px;border:1px solid var(--line);border-radius:8px;font:inherit"></textarea>
<p class="note" id="count"></p>
<p id="first" class="note"></p>
<ul id="checks" style="padding-left:20px"></ul>
<p><button id="copy" class="btn" type="button">Copy title</button> <button id="clean" class="btn secondary" type="button">Clean up automatically</button> <span class="note" id="msg"></span></p>
<div id="tagbox" style="display:none"><h2>3. Put the rest in your tags</h2><p class="note">Etsy suggests short titles, so use your 13 tags for the details, synonyms and occasions that didn't make the title. Ideas from what you typed:</p><p id="tagideas"></p><p><a class="btn secondary" id="tagslink" href="/etsy-tag-checker">Check these as Etsy tags</a></p></div>
</div>

<h2>What Etsy recommends for listing titles</h2>
<p>In its 2025 Seller Handbook article on well-crafted listings, Etsy gives this advice for titles:</p>
<ul>
<li><strong>Keep it short.</strong> Etsy suggests using fewer than 15 words, and says your title should be "short and easy to read".</li>
<li><strong>Name the item clearly</strong>, like "mug" or "dress", and put the most important traits upfront: color, material and size.</li>
<li><strong>Lead with your best words.</strong> Shoppers only see the first few words of a title in search results, especially on mobile.</li>
<li><strong>Occasions and recipients only if essential.</strong> Add holidays, occasions or "gift for…" only when they're part of what the item is. Otherwise, use tags.</li>
<li><strong>Move subjective words to the description.</strong> Words like "perfect" or "beautiful" don't describe the item.</li>
<li><strong>Don't repeat words</strong>, and don't add price, shipping or sale information.</li>
</ul>
<p>Etsy's Keywords 101 article adds that where a phrase sits in your title doesn't change its ranking, but long keyword lists can confuse shoppers. So put the words that best describe the item first for the shopper, not for the algorithm.</p>

<h2>Etsy's technical title rules</h2>
<table>
<tr><th>Rule</th><th>Limit</th></tr>
<tr><td>Length</td><td>Up to 140 characters</td></tr>
<tr><td>Allowed characters</td><td>Letters, numbers, punctuation, maths symbols, spaces, ™ © ®. Emoji and symbols such as $ ^ ` are rejected.</td></tr>
<tr><td>% : &amp; +</td><td>Each can be used only once</td></tr>
</table>
<p>The character rules come from Etsy's Open API listing reference, which states the same validation the listing form uses. The generator above checks all of them.</p>

<h2>Example: before and after</h2>
<table>
<tr><th></th><th>Title</th></tr>
<tr><td>Before</td><td>Beautiful Personalized Dog Collar, Personalized Leather Dog Collar, Perfect Gift for Dog Lovers, Custom Dog Collar, FREE SHIPPING</td></tr>
<tr><td>After</td><td>Personalized Leather Dog Collar, Brass Name Plate, Adjustable, Small to XL</td></tr>
</table>
<p>The "after" title names the item in the first four words, drops the repeats, the subjective words and the shipping note, and adds the details a shopper compares: material, name plate, sizes. "Gift for dog lovers" and "custom dog collar" move to the tags.</p>

<h2>Questions</h2>
<p><strong>Is this an AI title generator?</strong> No. It puts your own words in the order Etsy recommends and checks them against Etsy's rules. You know your product better than any tool, so the words stay yours.</p>
<p><strong>Should I use all 140 characters?</strong> No. Etsy now recommends short, readable titles of under about 15 words. Put extra keywords in your 13 tags. <a href="/etsy-tag-checker">Check your tags here</a>.</p>
<p><strong>Does Title Case matter?</strong> Etsy has no rule on it. Title Case is easy to scan, but avoid writing words in ALL CAPS.</p>
<p><strong>Selling on other marketplaces too?</strong> Amazon (75 characters for most categories since July 2026) and eBay (80) have shorter limits. <a href="/listing-title-checker">Check one title against every marketplace</a>.</p>
<p>A good title gets you found; your first photo gets the click. <a href="/etsy-thumbnail-crop">Preview your Etsy thumbnail crop</a> or <a href="/multi-marketplace-photos">resize your photos for Etsy and every other marketplace at once</a>.</p>

<h2>Official sources</h2>
<ul>
<li><a href="https://www.etsy.com/seller-handbook/article/1347574487014" rel="nofollow">Etsy Seller Handbook: The Anatomy of a Well-Crafted Etsy Listing (Aug 2025)</a></li>
<li><a href="https://www.etsy.com/seller-handbook/article/keywords-101-everything-you-need-to-know/382774281517" rel="nofollow">Etsy Seller Handbook: Keywords 101 (Aug 2025)</a></li>
<li><a href="https://developers.etsy.com/documentation/reference/#operation/createDraftListing" rel="nofollow">Etsy Open API v3: createDraftListing, title field</a></li>
</ul>
<p class="note">Rules last checked December 2026.</p>
<script>
(function(){
function $(i){return document.getElementById(i)}
function esc(x){return String(x).replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
var SMALL={a:1,an:1,and:1,or:1,for:1,with:1,of:1,the:1,in:1,on:1,to:1,at:1,by:1,from:1,nor:1,but:1};
var UNIT={oz:1,ml:1,cm:1,mm:1,kg:1,g:1,lb:1,lbs:1,ft:1};
var STOP={a:1,an:1,and:1,or:1,for:1,with:1,of:1,the:1,in:1,on:1,to:1,at:1,by:1,from:1,set:0,x:1};
var SUBJ=['perfect','beautiful','best','cute','amazing','unique','stunning','gorgeous','lovely','adorable','awesome','great','nice','pretty','wonderful','fabulous','exquisite','high quality','top quality','must have','must-have','trendy','incredible','fantastic','super cute'];
var PRICE=['free shipping','fast shipping','ships fast','ships free','quick shipping','same day shipping','on sale','sale','discount','cheap','clearance','bogo','best price','% off','percent off','deal'];
var OCC=["gift for her","gift for him","gift for mom","gift for dad","gifts for her","gifts for him","for her","for him","for mom","for dad","for women","for men","gift","gifts","christmas","xmas","birthday","wedding","anniversary","valentine","valentines","valentine's","mother's day","mothers day","father's day","fathers day","easter","halloween","graduation","bridesmaid"];
var BAD=/[^\p{L}\p{Nd}\p{P}\p{Sm}\p{Zs}™©®]/gu;
function tc(s){var i=0;return s.replace(/[\p{L}\p{N}'’]+/gu,function(w){var first=i++===0;if(/[A-Z]/.test(w.slice(1))||/\d/.test(w))return w;var l=w.toLowerCase();if(!first&&(SMALL[l]||UNIT[l]))return l;return l.charAt(0).toUpperCase()+l.slice(1)})}
function parts(){return $('details').value.split(/[,\n]+/).map(function(s){return s.trim().replace(/\s+/g,' ')}).filter(Boolean)}
function rx(p){return new RegExp('(^|[^\\p{L}\\p{N}])('+p.replace(/[.*+?^${}()|[\]\\]/g,'\\$&')+')(?=$|[^\\p{L}\\p{N}])','giu')}
function find(t,list){var out=[];list.forEach(function(p){if(rx(p).test(t)&&!out.some(function(o){return o.indexOf(p)>=0}))out.push(p)});return out}
function norm(w){w=w.toLowerCase().replace(/['’]s$/,'');if(w.length>3&&/[^s]s$/.test(w))w=w.slice(0,-1);return w}
function words(t){return (t.match(/[\p{L}\p{N}]+(?:['’\-][\p{L}\p{N}]+)*/gu)||[])}
var manual=false;
function build(){
 var item=$('item').value.trim().replace(/\s+/g,' '),ps=parts(),occ=$('occ').value.trim().replace(/\s+/g,' ');
 var all=(item?[item]:[]).concat(ps);if(occ&&$('ess').checked)all.push(occ);
 var t=all.join($('sep').value);if($('case').value==='title')t=tc(t);
 $('title').value=t;manual=false;$('msg').textContent='';check();
}
function tagIdeas(){
 var ids=[],seen={};function add(s){s=s.toLowerCase().replace(/[^\p{L}\p{N} '’\-]/gu,'').replace(/\s+/g,' ').trim();if(s&&[...s].length<=20&&!seen[s]){seen[s]=1;ids.push(s)}}
 add($('item').value);parts().forEach(add);var o=$('occ').value;if(o)add(o);
 var w=words($('item').value);if(w.length>=3)add(w.slice(-2).join(' '));if(w.length>=3)add(w.slice(-3).join(' '));
 return ids.slice(0,13);
}
function check(){
 var t=$('title').value,n=[...t].length,W=words(t),li=[];
 function add(level,html){li.push('<li style="color:'+(level==='bad'?'#b42318':level==='warn'?'#b54708':'var(--accent)')+'">'+(level==='bad'?'✗ ':level==='warn'?'! ':'✓ ')+html+'</li>')}
 $('count').innerHTML='<strong>'+n+'</strong> / 140 characters · <strong>'+W.length+'</strong> words';
 $('first').innerHTML=W.length?'Shoppers see the first few words first: <strong>'+esc(W.slice(0,5).join(' '))+'</strong>'+(W.length>5?' …':''):'';
 if(!t.trim()){$('checks').innerHTML='';$('tagbox').style.display='none';return}
 if(n>140)add('bad','Too long by '+(n-140)+' characters. Etsy allows 140.');else add('ok','Within Etsy\'s 140-character limit.');
 if(W.length>=15)add('warn','Etsy suggests fewer than 15 words. You have '+W.length+'. Move extra keywords to your tags.');else add('ok','Under 15 words, as Etsy suggests.');
 var bad=t.match(BAD);if(bad){var u=[...new Set(bad)];add('bad','Etsy rejects these characters: '+esc(u.join(' '))+' (emoji and symbols such as $ ^ ` aren\'t allowed).')}
 ['%',':','&','+'].forEach(function(c){var k=t.split(c).length-1;if(k>1)add('bad','"'+esc(c)+'" appears '+k+' times. Etsy allows each of % : &amp; + only once.')});
 var cnt={},rep=[];W.forEach(function(w){var k=norm(w);if(STOP[k]||/^\d+$/.test(k))return;cnt[k]=(cnt[k]||0)+1;if(cnt[k]===2)rep.push(w.toLowerCase())});
 if(rep.length)add('warn','Repeated words: <strong>'+esc(rep.join(', '))+'</strong>. Etsy suggests not repeating words; one mention is enough for search.');else add('ok','No repeated words.');
 var s=find(t,SUBJ);if(s.length)add('warn','Subjective words: <strong>'+esc(s.join(', '))+'</strong>. Etsy suggests moving these to the description.');
 var p=find(t,PRICE);if(p.length)add('warn','Price, shipping or sale words: <strong>'+esc(p.join(', '))+'</strong>. Etsy says titles don\'t need this information.');
 var o=$('ess').checked?[]:find(t,OCC);if(o.length)add('warn','Occasion or recipient words: <strong>'+esc(o.join(', '))+'</strong>. Keep them only if they\'re essential to what the item is; otherwise use tags.');
 var caps=W.filter(function(w){return w.length>=4&&/^[A-Z]+$/.test(w)});if(caps.length)add('warn','Words in ALL CAPS: <strong>'+esc(caps.join(', '))+'</strong>. Normal case is easier to read.');
 var item=$('item').value.trim().toLowerCase();
 if(item){var at=t.toLowerCase().indexOf(item);var lead=W.slice(0,6).join(' ').toLowerCase();
  if(at<0){var iw=words(item).map(norm);var hit=iw.filter(function(x){return W.slice(0,6).map(norm).indexOf(x)>=0}).length;if(hit<Math.min(2,iw.length))add('warn','Your item name ("'+esc($('item').value.trim())+'") isn\'t near the start. Etsy suggests naming the item clearly, up front.')}
  else if(words(t.slice(0,at)).length>3)add('warn','Your item name starts at word '+(words(t.slice(0,at)).length+1)+'. Move it to the start, where shoppers look first.');
  else add('ok','The item is named at the start.');}
 if(/\s{2,}|^\s|\s$/.test(t)||/([,|\-])\s*\1/.test(t))add('warn','Extra spaces or doubled separators. "Clean up" fixes these.');
 $('checks').innerHTML=li.join('');
 var ids=tagIdeas();$('tagbox').style.display=ids.length?'':'none';
 $('tagideas').innerHTML=ids.map(function(x){return '<code style="display:inline-block;margin:2px 4px 2px 0;padding:2px 6px;border:1px solid var(--line);border-radius:6px">'+esc(x)+'</code>'}).join('');
 $('tagslink').href='/etsy-tag-checker?tags='+encodeURIComponent(ids.join(', '));
}
function tidy(t){
 t=t.replace(/\s+/g,' ');
 for(var i=0;i<4;i++)t=t.replace(/\s*([,|])\s*(?:[,|\-–]\s*)+/g,'$1 ').replace(/\s+-\s+(?:[,|\-–]\s*)+/g,' - ');
 t=t.replace(/\s+,/g,',').replace(/,(?=\S)/g,', ').replace(/^[\s,|\-–]+|[\s,|\-–]+$/g,'').replace(/\s+/g,' ');
 return t.trim();
}
$('clean').onclick=function(){
 var t=$('title').value,removed=[];
 SUBJ.concat(PRICE).sort(function(a,b){return b.length-a.length}).forEach(function(p){t=t.replace(rx(p),function(m,a,b){removed.push(b);return a})});
 t=t.replace(BAD,function(c){removed.push(c);return ''});
 var segs=t.split(/(\s*[,|]\s*|\s+[-–]\s+)/).filter(function(x,j){return j%2===0}),sets=segs.map(function(seg){return words(seg).map(norm).filter(function(k){return !STOP[k]&&!/^\d+$/.test(k)})}),kept=[];
 segs.forEach(function(seg,i){var si=sets[i];var dup=si.length&&sets.some(function(sj,j){return j!==i&&sj.length&&si.every(function(k){return sj.indexOf(k)>=0})&&(sj.length>si.length||j<i)});
  if(dup)removed.push(seg.trim());else kept.push(seg.trim())});
 var sep=(t.match(/\s*([,|]|\s[-–]\s)\s*/)||[', '])[0].trim();sep=sep===','?', ':' '+sep+' ';
 t=tidy(kept.filter(Boolean).join(sep));
 ['%',':','&','+'].forEach(function(c){var k=0;t=t.split(c).map(function(seg,i){return seg}).reduce(function(a,seg,i){if(i===0)return seg;k++;return a+(k===1?c:(c==='&'||c==='+'?' and ':' '))+seg},'')});
 t=tidy(t);
 $('title').value=t;manual=true;check();
 var left=/Repeated words/.test($('checks').textContent);
 $('msg').textContent=(removed.length?'Removed: '+[...new Set(removed.map(function(x){return x.toLowerCase()}))].join(', ')+'.':'Nothing to remove.')+(left?' Some words still repeat inside other phrases: reword those yourself.':'');
};
$('copy').onclick=function(){var t=$('title').value;function done(){$('msg').textContent='Title copied.'}
 if(navigator.clipboard)navigator.clipboard.writeText(t).then(done,function(){prompt('Copy your title:',t)});else prompt('Copy your title:',t)};
['item','details','occ','ess','sep','case'].forEach(function(id){$(id).addEventListener('input',build);$(id).addEventListener('change',build)});
$('title').addEventListener('input',function(){manual=true;$('msg').textContent='';check()});
build();
})();
</script>
"""
guides["etsy-title-generator"]=("Etsy Title Generator: Build a Title Etsy Recommends (Free)", "Free Etsy title generator and checker: build a short listing title from your item and key details, then check it against Etsy's 140-character limit, character rules and 2025 title advice.", "legal", ETITLE)
EBTITLE = r"""
<h1>eBay title generator and character limit checker</h1>
<p class="lead">Build an eBay listing title from your item's brand, model and details in the order eBay suggests, fit as much as possible into the 80-character limit, and check it for the things eBay says can hurt your listing: ALL CAPS, asterisks, question marks, comparisons and irrelevant words. It also finds invisible characters that came along with a copy and paste and use up your 80. Free, no AI, nothing you type leaves your browser.</p>
<div class="card">
<h2 style="margin-top:0">1. Describe your item</h2>
<div style="display:flex;gap:12px;flex-wrap:wrap">
<div style="flex:1 1 140px"><label for="cond">Condition word (optional)</label><select id="cond"><option value="">None</option><option>New</option><option>New with Tags</option><option>New in Box</option><option>New without Tags</option><option>Pre-Owned</option><option>Vintage</option><option>Refurbished</option></select></div>
<div style="flex:1 1 140px"><label for="brand">Brand</label><input id="brand" type="text" value="Nike" autocomplete="off"></div>
</div>
<label for="item">What is it? Use the words a buyer would search for</label>
<input id="item" type="text" value="Boys Lace-Up Sneakers" autocomplete="off">
<label for="model">Model or product line (optional)</label>
<input id="model" type="text" value="" autocomplete="off" placeholder="e.g. Air Max 90, iPhone 15 Pro, Type III">
<label for="details">Details buyers filter by, most important first (one per line or separated by commas): size, color, material, style, capacity</label>
<textarea id="details" rows="3" style="width:100%;padding:10px;border:1px solid var(--line);border-radius:8px;font:inherit">Blue
Size 3</textarea>
<label for="mpn">Model or part number (optional)</label>
<input id="mpn" type="text" value="AB0011-234" autocomplete="off">
<label for="extra">Extra keywords, only if true of the item (optional, used last if there's room)</label>
<input id="extra" type="text" value="" autocomplete="off" placeholder="e.g. Kids Running Shoes">
<div><label for="case">Capitalization</label><select id="case"><option value="keep">Keep as typed</option><option value="title">Title Case</option></select></div>
<h2>2. Your title</h2>
<label for="title">Edit it here, or paste an existing eBay title to check it</label>
<textarea id="title" rows="2" style="width:100%;padding:10px;border:1px solid var(--line);border-radius:8px;font:inherit"></textarea>
<p class="note" id="count"></p>
<div style="height:8px;background:#eee;border-radius:4px;overflow:hidden"><div id="bar" style="height:8px;width:0;background:var(--accent)"></div></div>
<p class="note" id="left"></p>
<ul id="checks" style="padding-left:20px"></ul>
<p><button id="copy" class="btn" type="button">Copy title</button> <button id="clean" class="btn secondary" type="button">Clean up automatically</button> <span class="note" id="msg"></span></p>
</div>

<h2>What eBay recommends for listing titles</h2>
<p>eBay's own advice, from its Seller Center and help pages:</p>
<ul>
<li><strong>Use the 80 characters.</strong> eBay matches buyers' searches against listing titles, and its Seller Center says: "You've got 80 characters to use, so use as many as you can." eBay's seller education site adds that titles over 60 characters have a 1.5 times greater chance of selling.</li>
<li><strong>Include the brand, model or type, color, style and model number.</strong> eBay's example: <em>Nike Boys Blue Lace-Up Sneakers Size 3 AB0011-234</em>. Its suggested format is condition, brand, product name, model number, then variants such as size and color, then an extra keyword.</li>
<li><strong>Write it clearly, with correct spelling.</strong> Buyers search for real words, so a misspelled brand or model can keep you out of results.</li>
<li><strong>No special characters or irrelevant words.</strong> eBay says to avoid writing whole words in capitals and putting asterisks or other markers between words, because these can lower your listing in search results.</li>
<li><strong>Put the rest in item specifics.</strong> Size, color, style and other details also go in item specifics, which buyers use to filter search results.</li>
</ul>

<h2>What eBay's search manipulation policy doesn't allow in titles</h2>
<table>
<tr><th>Not allowed</th><th>Example</th></tr>
<tr><td>Keywords unrelated to the item, or popular words added to get more views</td><td>"Wireless Earbuds not Apple AirPods"</td></tr>
<tr><td>Keywords with question marks</td><td>"Gold Ring 14k?"</td></tr>
<tr><td>Comparisons with other products</td><td>"Better than Brand X", "like Brand Y"</td></tr>
<tr><td>"fits", "for" or "compatible with" before the brand name of jewelry, clothing, accessories or universal items</td><td>"Charm fits Pandora"</td></tr>
<tr><td>Compatible vehicles in the title (use the parts compatibility list instead)</td><td>"Brake pads Ford F-150 Chevy Silverado"</td></tr>
<tr><td>Different brands or models in one listing</td><td>"Nike Adidas Puma Sneakers Lot" for separate items</td></tr>
</table>
<p>For accessories, eBay allows "for", "fits" or "compatible with" <em>before the name of the item it works with</em>, such as "Phone Case for iPhone 15 Pro". The checker above flags these words so you can make sure they're used that way.</p>

<h2 id="limit">eBay title character limit in 2026</h2>
<p><strong>An eBay title can be up to 80 characters, including spaces and punctuation.</strong> A subtitle can be up to 55 characters and costs extra.</p>
<div class="tablewrap"><table>
<tr><th>Field</th><th>Limit</th><th>Cost on eBay.com</th></tr>
<tr><td>Title</td><td>80 characters</td><td>Included</td></tr>
<tr><td>Subtitle, fixed price listing</td><td>55 characters</td><td>$2.00 if the item price is up to $150, $6.00 above that</td></tr>
<tr><td>Subtitle, auction up to 10 days</td><td>55 characters</td><td>$1.50 if the starting price is up to $150, $3.00 above that</td></tr>
</table></div>
<p class="note">Subtitle fees are for sellers without a Store, checked December 2026. Fees can differ by category and Store plan, so check the amount eBay shows before you list.</p>
<h2 id="too-long">"Title too long" when you count fewer than 80?</h2>
<p>Paste the title into the box above. These are the usual things to look for:</p>
<ul>
<li><strong>Invisible characters.</strong> Text copied from a website, PDF, spreadsheet or chat app can carry zero-width spaces, direction marks or soft hyphens. You can't see them, but they are characters. The checker counts them and "Clean up automatically" removes them.</li>
<li><strong>Extra spaces.</strong> Double spaces and a space at either end count too.</li>
<li><strong>Emoji.</strong> One emoji can be stored as two or more characters, and eBay advises against special characters in titles anyway.</li>
<li><strong>Your category.</strong> Sellers on eBay's community forum report lower limits in a few categories. We couldn't find an official list, so if a clean title is still refused, go by the number the listing form shows.</li>
</ul>

<h2>Questions</h2>
<p><strong>Is this an AI title generator?</strong> No. It puts your own words in the order eBay recommends, fits as many as possible into 80 characters and checks them against eBay's rules. Every word in an eBay title has to be true of the item, so the words should come from you.</p>
<p><strong>Should I write "New" in the title?</strong> eBay already shows the condition you pick, so it's optional. eBay's suggested format starts with it, and it can help buyers who search for "new". If it doesn't fit, drop it before a detail buyers filter by.</p>
<p><strong>Do I need commas?</strong> No. eBay's own examples use plain spaces, which saves characters for more keywords.</p>
<p><strong>What if my details don't fit?</strong> The generator adds details in the order you list them and shows what didn't fit. Put those in item specifics and the description.</p>
<p><strong>Selling on Amazon or Etsy too?</strong> Amazon allows 75 characters for most categories since July 2026, and Etsy recommends short titles. <a href="/listing-title-checker">Check one title against every marketplace</a> or use the <a href="/etsy-title-generator">Etsy title generator</a>.</p>
<p>Next: <a href="/ebay-fee-calculator">work out your eBay fees and profit</a>, check <a href="/ebay-photo-size">eBay's photo size rules</a>, or <a href="/multi-marketplace-photos">resize your photos for eBay and every other marketplace at once</a>.</p>

<h2>Official sources</h2>
<ul>
<li><a href="https://www.ebay.com/sellercenter/listings/create-listings" rel="nofollow">eBay Seller Center: Create great listings</a></li>
<li><a href="https://www.ebay.com/help/selling/listings/writing-effective-title?id=4166" rel="nofollow">eBay Help: Optimizing your listings for Best Match</a></li>
<li><a href="https://www.ebay.com/help/Policy/-/Search_and_browse_manipulation_policy?id=4243" rel="nofollow">eBay Help: Search and browse manipulation policy</a></li>
<li><a href="https://export.ebay.com/en/growth/listings/how-optimize-your-listings/tips-listing-optimization/" rel="nofollow">eBay seller education: Tips on listing optimization</a></li>
<li><a href="https://developer.ebay.com/api-docs/user-guides/static/trading-user-guide/listing-title.html" rel="nofollow">eBay Developers: Listing title (80 characters; subtitle 55)</a></li>
<li><a href="https://www.ebay.com/help/selling/fees-credits-invoices/selling-fees?id=4822" rel="nofollow">eBay Help: Selling fees (subtitle prices)</a></li>
</ul>
<p class="note">Rules last checked December 2026.</p>
<script>
(function(){
function $(i){return document.getElementById(i)}
function esc(x){return String(x).replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
var MAX=80;
var SMALL={a:1,an:1,and:1,or:1,for:1,with:1,of:1,the:1,in:1,on:1,to:1,at:1,by:1,from:1};
var STOP={a:1,an:1,and:1,or:1,for:1,with:1,of:1,the:1,in:1,on:1,to:1,at:1,by:1,from:1,x:1,size:1};
var CAPSOK={NEW:1,NWT:1,NWOT:1,NIB:1,NIP:1,BNIB:1,BNWT:1,NOS:1,OEM:1,USB:1,LED:1,LCD:1,HDMI:1,DVD:1,UHD:1,USA:1,XXL:1,XXXL:1,XXS:1,XL:1,XS:1,EUC:1,VGC:1,GPS:1,RGB:1,AWD:1,ATV:1,UTV:1,SSD:1,HDD:1,RAM:1,DDR4:1,DDR5:1,NFL:1,NBA:1,MLB:1,NHL:1,PSA:1,BGS:1,CGC:1,SGC:1,MPN:1,UPC:1,ISBN:1,ASIN:1,IPHONE:0};
var JUNK=['wow','l@@k','look','must see','must have','free shipping','fast shipping','free ship','ships fast','ships free','same day shipping','quick ship','no reserve','hot','sale','on sale','cheap','deal','best price','great deal','check it out','awesome','amazing','nice','sexy','beautiful','gorgeous','stunning'];
var CMP=['not','like','similar to','same as','better than','alternative to','dupe','inspired by','style of','compare to','comparable to','look alike','lookalike','knockoff','replica'];
var HID=/[\u0000-\u0008\u000B-\u001F\u007F-\u009F\u00AD\u034F\u061C\u115F\u1160\u180B-\u180F\u200B-\u200F\u2028-\u202E\u2060-\u206F\u3164\uFE00-\uFE0F\uFEFF\uFFA0]/g;
var FITS=['fits','fit for','compatible with','compatible for','works with','for use with'];
function tc(s){var i=0;return s.replace(/[\p{L}\p{N}'’]+/gu,function(w){var first=i++===0;if(/[A-Z]/.test(w.slice(1))||/\d/.test(w))return w;var l=w.toLowerCase();if(!first&&SMALL[l])return l;return l.charAt(0).toUpperCase()+l.slice(1)})}
function clean(s){return s.trim().replace(/\s+/g,' ')}
function parts(id){return $(id).value.split(/[,\n]+/).map(clean).filter(Boolean)}
function rx(p){return new RegExp('(^|[^\\p{L}\\p{N}@])('+p.replace(/[.*+?^${}()|[\]\\]/g,'\\$&')+')(?=$|[^\\p{L}\\p{N}@])','giu')}
function find(t,list){var out=[];list.forEach(function(p){if(rx(p).test(t)&&!out.some(function(o){return o.indexOf(p)>=0}))out.push(p)});return out}
function norm(w){w=w.toLowerCase().replace(/['’]s$/,'');if(w.length>3&&/[^s]s$/.test(w))w=w.slice(0,-1);return w}
function words(t){return (t.match(/[\p{L}\p{N}]+(?:['’\-.\/][\p{L}\p{N}]+)*/gu)||[])}
function len(s){return [...s].length}
var dropped=[];
function build(){
 var cond=$('cond').value,brand=clean($('brand').value),item=clean($('item').value),model=clean($('model').value),mpn=clean($('mpn').value);
 var core=[cond,brand,item,model].filter(Boolean);
 // optional pieces, in priority order: details (as listed), part number, extras
 var opt=parts('details').map(function(s){return {g:'d',s:s}});if(mpn)opt.push({g:'m',s:mpn});parts('extra').forEach(function(s){opt.push({g:'e',s:s})});
 var keep=[];dropped=[];
 function assemble(k){var d=k.filter(function(o){return o.g==='d'}).map(function(o){return o.s}),m=k.filter(function(o){return o.g==='m'}).map(function(o){return o.s}),e=k.filter(function(o){return o.g==='e'}).map(function(o){return o.s});return core.concat(d,m,e).join(' ')}
 var cs=$('case').value==='title';
 opt.forEach(function(o){var t=assemble(keep.concat([o]));if(cs)t=tc(t);if(len(t)<=MAX)keep.push(o);else dropped.push(o.s)});
 var t=assemble(keep);if(cs)t=tc(t);
 $('title').value=t;$('msg').textContent='';check(true);
}
function check(fromBuild){
 var t=$('title').value,n=len(t),W=words(t),li=[];
 function add(level,html){li.push('<li style="color:'+(level==='bad'?'#b42318':level==='warn'?'#b54708':'var(--accent)')+'">'+(level==='bad'?'✗ ':level==='warn'?'! ':'✓ ')+html+'</li>')}
 $('count').innerHTML='<strong>'+n+'</strong> / '+MAX+' characters · <strong>'+W.length+'</strong> words';
 $('bar').style.width=Math.min(100,n/MAX*100)+'%';$('bar').style.background=n>MAX?'#b42318':n>=60?'var(--accent)':'#b54708';
 var lt=fromBuild&&dropped.length?'Didn\'t fit, put in item specifics or the description: <strong>'+esc(dropped.join(', '))+'</strong>':'';
 $('left').innerHTML=lt;
 if(!t.trim()){$('checks').innerHTML='';return}
 if(n>MAX)add('bad','Too long by '+(n-MAX)+' characters. eBay allows 80.');
 else if(n<60)add('warn','Only '+n+' characters. eBay suggests using as many of the 80 as you can, and says titles over 60 characters are more likely to sell. Add a detail buyers search for: size, color, material, model number.');
 else add('ok','Uses '+n+' of 80 characters'+(n<MAX?' ('+(MAX-n)+' left)':'')+'.');
 var hid=(t.match(HID)||[]).length;if(hid)add('bad','<strong>'+hid+' invisible character'+(hid>1?'s':'')+'</strong> found, probably from a copy and paste. '+(hid>1?'They use':'It uses')+' up your 80. Without '+(hid>1?'them':'it')+' the title is '+(n-hid)+' characters. "Clean up automatically" removes '+(hid>1?'them':'it')+'.');
 if(/\?/.test(t))add('bad','Question mark found. eBay\'s search manipulation policy doesn\'t allow keywords with question marks.');
 var marks=t.match(/[*~!#^_=<>|\[\]{}]|@@|[★☆✔✓♥❤✨🔥➡►•]|\p{Extended_Pictographic}/gu);
 if(marks)add('warn','Special characters or markers: <strong>'+esc([...new Set(marks)].join(' '))+'</strong>. eBay says asterisks and other markers between words can lower your listing in search.');
 var caps=W.filter(function(w){return /^[A-Z]{4,}$/.test(w)&&!CAPSOK[w]});
 var letters=t.replace(/[^\p{L}]/gu,''),up=letters.replace(/[^\p{Lu}]/gu,'');
 if(letters.length>15&&up.length/letters.length>0.7)add('warn','Most of the title is in capitals. eBay advises against writing whole words in capitals; it can lower your ranking.');
 else if(caps.length)add('warn','Words in ALL CAPS: <strong>'+esc(caps.join(', '))+'</strong>. eBay advises against this (common abbreviations like NWT, USB, OEM are fine).');
 else add('ok','No ALL-CAPS words.');
 var j=find(t,JUNK);if(j.length)add('warn','Words that don\'t describe the item: <strong>'+esc(j.join(', '))+'</strong>. Buyers don\'t search for these; use the space for brand, model, size or color. Shipping and price show elsewhere on eBay.');
 var tl=t.toLowerCase().replace(/\blike[\s-]+new\b/g,'');
 var c=find(tl,CMP);if(c.length)add('bad','Comparison or "not" words: <strong>'+esc(c.join(', '))+'</strong>. eBay doesn\'t allow comparisons with other products or keywords unrelated to the item (e.g. "not Apple"). Remove any other brand names.');
 var f=find(t,FITS);if(f.length)add('warn','Contains <strong>'+esc(f.join(', '))+'</strong>. eBay allows this only before the name of the item yours works with (e.g. "Case fits iPhone 15"), never before a brand name on jewelry, clothing, accessories or universal items, and compatible vehicles go in the compatibility list, not the title.');
 var cnt={},rep=[];W.forEach(function(w){var k=norm(w);if(STOP[k]||/^\d+$/.test(k)||k.length<2)return;cnt[k]=(cnt[k]||0)+1;if(cnt[k]===2)rep.push(w.toLowerCase())});
 if(rep.length)add('warn','Repeated words: <strong>'+esc(rep.join(', '))+'</strong>. Once is enough for eBay search; use the characters for something new.');else add('ok','No repeated words.');
 var brand=clean($('brand').value).toLowerCase();
 if(brand){var bi=t.toLowerCase().indexOf(brand);if(bi<0)add('warn','Your brand ("'+esc(clean($('brand').value))+'") isn\'t in the title. eBay suggests including it; many buyers search by brand. If it\'s unbranded, clear the brand box.');else if(words(t.slice(0,bi)).length>2+words($('cond').value).length)add('warn','Your brand starts at word '+(words(t.slice(0,bi)).length+1)+'. eBay\'s suggested format puts it near the start.');else add('ok','Brand near the start.');}
 if(/\s{2,}|^\s|\s$/.test(t)||/([,\-|\/])\s*\1/.test(t))add('warn','Extra spaces or doubled punctuation. "Clean up" fixes these.');
 if(/,/.test(t))add('ok','Tip: commas aren\'t needed on eBay. Removing them frees characters ("Clean up" does this).');
 $('checks').innerHTML=li.join('');
}
$('clean').onclick=function(){
 var t=$('title').value,removed=[],hid=(t.match(HID)||[]).length;t=t.replace(HID,'');
 t=t.replace(/\blike[\s-]+new\b/gi,function(m){return m.replace(/[\s-]+/,'\u0001')});
 JUNK.slice().sort(function(a,b){return b.length-a.length}).forEach(function(p){t=t.replace(rx(p),function(m,a,b){removed.push(b);return a})});
 t=t.replace(/\u0001/g,' ');
 t=t.replace(/[?*~!#^_=<>|\[\]{}★☆✔✓♥❤✨🔥➡►•]|@@|\p{Extended_Pictographic}/gu,function(c){removed.push(c);return ' '});
 t=t.replace(/,/g,' ');
 // repeated words: keep first
 var seen={};t=t.replace(/[\p{L}\p{N}]+(?:['’\-.\/][\p{L}\p{N}]+)*/gu,function(w){var k=norm(w);if(STOP[k]||/^\d+$/.test(k)||k.length<2)return w;if(seen[k]){removed.push(w);return ''}seen[k]=1;return w});
 // ALL CAPS long words to Title Case
 t=t.replace(/\b[A-Z]{4,}\b/g,function(w){return CAPSOK[w]?w:w.charAt(0)+w.slice(1).toLowerCase()});
 t=t.replace(/\s+/g,' ').replace(/\s*([\-\/])\s*\1+/g,' $1 ').replace(/^[\s\-\/]+|[\s\-\/]+$/g,'').replace(/\s+/g,' ').trim();
 $('title').value=t;check(false);
 $('msg').textContent=(hid?'Removed '+hid+' invisible character'+(hid>1?'s':'')+'. ':'')+(removed.length?'Removed: '+[...new Set(removed.map(function(x){return x.toLowerCase()}))].join(' ')+'. Comparison and "fits" words are left for you to review.':hid?'':'Nothing to remove.');
};
$('copy').onclick=function(){var t=$('title').value;function done(){$('msg').textContent='Title copied.'}
 if(navigator.clipboard)navigator.clipboard.writeText(t).then(done,function(){prompt('Copy your title:',t)});else prompt('Copy your title:',t)};
['cond','brand','item','model','details','mpn','extra','case'].forEach(function(id){$(id).addEventListener('input',build);$(id).addEventListener('change',build)});
$('title').addEventListener('input',function(){$('msg').textContent='';check(false)});
build();
})();
</script>
"""
guides["ebay-title-generator"]=("eBay Title Generator and 80-Character Limit Checker (2026)", "eBay titles can be up to 80 characters in 2026. Build one in eBay's suggested order, count it, and find invisible characters, ALL CAPS and words eBay doesn't allow. Free.", "legal", EBTITLE)
UNEDIT = r"""
<h1>Etsy unedited photo checker</h1>
<p class="lead">Most Etsy listings now need at least one unedited photo of the real item. Drop your photos in to look for traces of AI or editing apps in the file, then crop, resize or convert them without any AI. Your photos stay in your browser.</p>
<div class="card">
<div id="drop" class="drop" tabindex="0" role="button">Drop photos here or click to choose (JPG, PNG, WebP, HEIC)</div>
<input id="file" type="file" accept="image/*,.heic,.heif" multiple hidden>
<div class="controls">
<div><label for="shape">Shape of the Etsy-ready copy</label><select id="shape"><option value="keep">Keep the original shape</option><option value="1">Crop to square</option><option value="1.3333">Crop to landscape 4:3</option></select></div>
<div><label for="size">Size</label><select id="size"><option value="2000">Shortest side 2000 px</option><option value="3000">Shortest side 3000 px</option><option value="0">Don't resize</option></select></div>
</div>
<p><button id="zip" class="btn" disabled>Download all copies as ZIP (Pro)</button></p>
<p id="status" class="note" aria-live="polite"></p>
<div id="res"></div>
</div>
<p class="note">Checking is free for any number of photos. Copies are free for 10 photos per batch, downloaded one by one. <a href="/pricing">Pro</a> is a one-time $19 for unlimited photos and ZIP downloads on every ShopPhoto Kit tool.</p>

<h2>What Etsy's unedited photo rule says</h2>
<p>Etsy announced the rule on October 22, 2026 and relaxed it in early November. As it stands in December 2026:</p>
<ul>
<li>Most listings need <strong>at least one unedited photo of the actual item against a real background</strong>.</li>
<li>One per listing is enough, even with several variations.</li>
<li>It doesn't have to be the first photo.</li>
<li>A video doesn't count in its place.</li>
<li>Etsy plans to start proactive enforcement in <strong>early 2027</strong> and says it will give notice first. If a buyer opens a case because the item is materially different and your photos don't meet the rule, you may already have to refund.</li>
</ul>

<h2>What you can and can't do to that one photo</h2>
<div class="tablewrap"><table>
<tr><th>Change</th><th>On the unedited photo</th><th>On your other photos</th></tr>
<tr><td>Crop</td><td>Yes, without AI tools</td><td>Yes</td></tr>
<tr><td>Resize</td><td>Yes, without AI tools</td><td>Yes</td></tr>
<tr><td>Add a watermark</td><td>Yes, without AI tools</td><td>Yes</td></tr>
<tr><td>Change the file format, such as HEIC to JPG</td><td>Yes, without AI tools</td><td>Yes</td></tr>
<tr><td>Fix lighting or color</td><td>No</td><td>Yes, if the item still looks the way it really does</td></tr>
<tr><td>Remove or replace the background</td><td>No</td><td>Yes, if the item still looks the way it really does</td></tr>
<tr><td>AI edits</td><td>No. Etsy says its systems may flag the photo</td><td>Yes, if the item still looks the way it really does</td></tr>
</table></div>
<p>The copies made on this page only use the changes in the first four rows: a plain crop, a plain resize and saving as JPG. No AI is involved, and colors, light and background are left alone. It never enlarges a small photo or adds edges.</p>

<h2>Which listings have different rules?</h2>
<div class="tablewrap"><table>
<tr><th>What you sell</th><th>What to show</th></tr>
<tr><td>Print on demand on standard products</td><td>A stock mockup can be used if the owner of the stock photo allows it</td></tr>
<tr><td>Printables, templates and other digital files</td><td>A preview or excerpt of what the buyer gets</td></tr>
<tr><td>Digital items with nothing to see, such as audio</td><td>A picture that represents the item and doesn't mislead</td></tr>
<tr><td>Custom and made-to-order items</td><td>Photos of finished pieces you've made before</td></tr>
<tr><td>Patterns, recipes and seeds</td><td>A real, unedited photo of a finished result. For grid patterns such as cross-stitch, a digital preview of the design can be used</td></tr>
</table></div>
<p class="note">This is a summary. Read Etsy's Listing Image Requirements, linked below, for your type of item.</p>

<h2>How the checker works, and what it can't tell</h2>
<p>Cameras, editing apps and AI tools often write notes into a photo file. The checker reads those notes: camera model, editing software, Content Credentials and the standard label for AI-made images.</p>
<ul>
<li><strong>"AI label found"</strong> means the file itself says AI was used. Use a different photo.</li>
<li><strong>"Editing app found"</strong> means an app such as Photoshop, Lightroom or Canva saved the file. If you only cropped or resized, that's allowed. If you changed light, color or background, go back to the original.</li>
<li><strong>"Looks like a camera file"</strong> means there's a camera model and no editing notes. That's a good sign, not proof.</li>
<li><strong>"No notes in the file"</strong> is common. Screenshots, messaging apps and many websites remove them, so nothing can be said either way.</li>
</ul>
<p>Etsy hasn't published how its own detection works, so no tool can promise that a photo will pass. The safest choice is a photo straight from your camera, kept in its original file.</p>

<h2>Getting ready before early 2027</h2>
<ol>
<li>Start with your best sellers and the listings where every photo has a white or replaced background.</li>
<li>Take one plain photo of each: the real item, on a real table, shelf or wall, in daylight, with no filter.</li>
<li>Turn off filters and "enhance" options in your camera app, and don't use its AI erase or expand tools.</li>
<li>Check the photo here, download the Etsy-ready copy, and add it anywhere in the listing.</li>
<li>Keep the original file in case you need to appeal.</li>
</ol>

<h2>Questions</h2>
<p><strong>Can I use a white background photo?</strong> As one of your other photos, yes. If the white background was added or cleaned up afterwards, it can't be the unedited one. Don't run your unedited photo through our <a href="/square-white-background">white background tool</a>.</p>
<p><strong>Can I add white edges to make it square?</strong> Etsy's list of allowed changes doesn't mention adding edges, so crop instead.</p>
<p><strong>Do iPhone HEIC photos work?</strong> Yes. They're checked and saved as JPG here. For a whole folder, use the <a href="/heic-to-jpg">HEIC to JPG converter</a>.</p>
<p><strong>Do copies keep the notes in the file?</strong> No. Saving a new copy drops them, including location. Photos with an AI label don't get a copy here.</p>
<p>Next: <a href="/etsy-image-size">Etsy's photo size rules</a>, <a href="/etsy-thumbnail-crop">preview how your first photo gets cropped</a>, or <a href="/watermark-product-photos">add a watermark without AI</a>.</p>

<h2>Official sources</h2>
<ul>
<li><a href="https://community.etsy.com/forum/announcements-290/topic/updated-nov-6-important-updates-to-ai-on-etsy-190573/" rel="nofollow">Etsy announcement, updated November 6, 2026</a></li>
<li><a href="https://www.etsy.com/seller-handbook/article/1522733284810" rel="nofollow">Etsy Seller Handbook: updates to AI on Etsy, October 22, 2026</a></li>
<li><a href="https://www.etsy.com/legal/policy/listing-image-requirements/25396267" rel="nofollow">Etsy: Listing Image Requirements</a></li>
</ul>
<p class="note">Last checked December 24, 2026. ShopPhoto Kit isn't connected to Etsy. HEIC decoding uses heic-to and libheif (LGPL-3.0); see <a href="/vendor/LICENSES.txt">licenses</a>.</p>
<style>.row{display:grid;grid-template-columns:72px 1fr;gap:12px;align-items:start;border-top:1px solid var(--line);padding:12px 0;font-size:14px}.row img{width:72px;height:72px;object-fit:contain;background:#f3f3ef;border-radius:6px}.row .n{word-break:break-all;color:var(--muted,#666)}.row p{margin:2px 0}</style>
<script src="https://cdnjs.cloudflare.com/ajax/libs/jszip/3.10.1/jszip.min.js"></script>
<script>
(function(){
var FREE_LIMIT=10;function isPro(){try{return localStorage.getItem('spk_pro')==='1'}catch(e){return false}}
function $(i){return document.getElementById(i)}
var items=[],lib=null,run=0,drop=$('drop'),input=$('file');
drop.onclick=function(){input.click()};drop.onkeydown=function(e){if(e.key==='Enter'||e.key===' '){e.preventDefault();input.click()}};
drop.ondragover=function(e){e.preventDefault();drop.classList.add('over')};drop.ondragleave=function(){drop.classList.remove('over')};
drop.ondrop=function(e){e.preventDefault();drop.classList.remove('over');add(e.dataTransfer.files)};input.onchange=function(){add(input.files);input.value=''};
function isHeic(f){return /\.(heic|heif)$/i.test(f.name)||/heic|heif/i.test(f.type)}
function loadLib(){if(lib)return lib;lib=new Promise(function(res,rej){var t=document.createElement('script');t.src='/vendor/heic-to-1.6.7.js';t.onload=function(){res(window.HeicTo)};t.onerror=function(){lib=null;rej(new Error('Could not load the HEIC decoder. Check your connection and try again.'))};document.head.appendChild(t)});return lib}
function img(b){return new Promise(function(res,rej){var u=URL.createObjectURL(b),i=new Image();i.onload=function(){res({s:i,w:i.naturalWidth,h:i.naturalHeight,done:function(){URL.revokeObjectURL(u)}})};i.onerror=function(){URL.revokeObjectURL(u);rej(new Error('unreadable'))};i.src=u})}
async function open(f){try{return await img(f)}catch(e){if(!isHeic(f))throw new Error('This file could not be opened.')}
 var H=await loadLib(),b;try{b=await H({blob:f,type:'bitmap'})}catch(e){throw new Error('This HEIC file could not be decoded.')}
 return {s:b,w:b.width,h:b.height,done:function(){if(b.close)b.close()}}}
function find(a,t,from){var n=t.length,c=t.charCodeAt(0),i=(from||0)-1;while((i=a.indexOf(c,i+1))>=0){var k=1;while(k<n&&a[i+k]===t.charCodeAt(k))k++;if(k===n)return i}return -1}
function has(a,t){return find(a,t)>=0}
// read Make, Model and Software from the first EXIF block, wherever the container keeps it
function exif(a){var from=0,p;while((p=find(a,'Exif\0\0',from))>=0){var r=tiff(a,p+6);if(r)return r;from=p+6}
 p=find(a,'EXIF');if(p>=0){var r2=tiff(a,p+8);if(r2)return r2}p=find(a,'eXIf');if(p>=0)return tiff(a,p+4)||{};return {}}
function tiff(a,o){var le=a[o]===73&&a[o+1]===73;if(!le&&!(a[o]===77&&a[o+1]===77))return null;var d=new DataView(a.buffer,a.byteOffset+o),out={};
 try{if(d.getUint16(2,le)!==42)return null;var i=d.getUint32(4,le),n=d.getUint16(i,le);
 for(var k=0;k<n&&k<200;k++){var e=i+2+k*12,t=d.getUint16(e,le),nm={271:'make',272:'model',305:'software'}[t];if(!nm||d.getUint16(e+2,le)!==2)continue;
  var c=Math.min(d.getUint32(e+4,le),120),q=c<=4?e+8:d.getUint32(e+8,le),s='';for(var j=0;j<c;j++){var b=d.getUint8(q+j);if(!b)break;s+=String.fromCharCode(b)}out[nm]=s.trim()}
 }catch(x){}return out}
var APPS=['Photoshop','Lightroom','Canva','GIMP','Snapseed','Affinity Photo','Pixelmator','PicsArt','Photoroom','Luminar','Capture One','CorelDRAW','PaintShop','paint.net','Paint.NET','Photopea','Facetune','VSCO','Darktable','darktable','RawTherapee','Fotor','BeFunky','Topaz','Remini','Meitu','CapCut'];
function xmpText(a){var s=find(a,'<x:xmpmeta');if(s<0)s=find(a,'<rdf:RDF');if(s<0)return '';var e=find(a,'</rdf:RDF>',s);return new TextDecoder().decode(a.subarray(s,Math.min(e<0?s+200000:e+10,s+2000000)))}
function inspect(a){
 var x=exif(a),xmp=xmpText(a),ai=[],app='',m;
 if(has(a,'rainedAlgorithmicMedia'))ai.push('the standard label for AI-made or AI-edited images');
 if(/(Made|Edited|Created) with (Google )?AI/i.test(xmp)||has(a,'Edited with Google AI')||has(a,'Made with Google AI'))ai.push('a "made or edited with AI" credit');
 if(a[0]===137&&a[1]===80&&(has(a,'tEXtparameters')||has(a,'iTXtparameters')||has(a,'tEXtprompt')||has(a,'tEXtworkflow')))ai.push('AI image generator settings');
 if((m=/(Midjourney|DALL[·-]?E|Stable Diffusion|Adobe Firefly|Gemini|ChatGPT|GPT-4o)/i.exec((x.software||'')+' '+xmp)))ai.push('the name '+m[1]);
 var hay=(x.software||'')+' '+((/CreatorTool(?:="|>)([^"<]*)/.exec(xmp)||[])[1]||'')+' '+(xmp.match(/softwareAgent="([^"]*)"/g)||[]).join(' ');
 APPS.some(function(n){if(hay.indexOf(n)>=0){app=n;return true}});
 if(!app&&/crs:(HasSettings|Exposure2012|Version)/.test(xmp))app='Lightroom or Camera Raw';
 var cam=[x.make,x.model].filter(Boolean).join(' ');if(x.make&&x.model&&x.model.toLowerCase().indexOf(x.make.toLowerCase())===0)cam=x.model;
 return {ai:ai,app:app,cam:cam,cred:has(a,'c2pa.claim')||has(a,'c2pa.assertions')}}
function verdict(r){
 if(r.ai.length)return ['bad','✗ AI label found','The file contains '+r.ai.join(' and ')+'. Don\'t use it as your unedited photo.'];
 if(r.app)return ['warn','! Editing app found: '+r.app,'Fine if you only cropped, resized, added a watermark or changed the format. If you changed light, color or background, go back to the original.'];
 if(r.cam)return ['ok','✓ Looks like a camera file','Taken with '+r.cam+', with no editing notes in the file.'];
 return ['warn','? No notes in the file','Nothing shows how this photo was made. Use the original from your camera or phone if you still have it.']}
function blob(c,q){return new Promise(function(r){c.toBlob(r,'image/jpeg',q)})}
async function copy(p){
 var ar=$('shape').value,sw=p.w,sh=p.h;if(ar!=='keep'){ar=+ar;if(sw/sh>ar)sw=Math.round(sh*ar);else sh=Math.round(sw/ar)}
 var t=+$('size').value,r=t?Math.min(1,t/Math.min(sw,sh)):1,c=document.createElement('canvas');c.width=Math.round(sw*r);c.height=Math.round(sh*r);
 var x=c.getContext('2d');x.fillStyle='#fff';x.fillRect(0,0,c.width,c.height);x.imageSmoothingQuality='high';x.drawImage(p.s,(p.w-sw)/2,(p.h-sh)/2,sw,sh,0,0,c.width,c.height);
 var q=.92,b=await blob(c,q);while(b.size>1e6&&q>.6){q-=.08;b=await blob(c,q)}
 var o={b:b,W:c.width,H:c.height};c.width=c.height=0;return o}
function kb(n){return n>=1e6?(n/1e6).toFixed(2)+' MB':Math.round(n/1e3)+' KB'}
function el(t,txt,cls){var e=document.createElement(t);if(txt)e.textContent=txt;if(cls)e.className=cls;return e}
var files=[];
function add(l){files=[].slice.call(l).filter(function(f){return f.type.indexOf('image/')===0||isHeic(f)});go()}
['shape','size'].forEach(function(i){$(i).onchange=function(){if(files.length)go()}});
async function go(){
 var me=++run,used={},made=0,cnt={bad:0,warn:0,ok:0},failed=0;items.forEach(function(o){URL.revokeObjectURL(o.u)});items=[];$('res').innerHTML='';$('zip').disabled=true;
 if(!files.length){$('status').textContent='No photos found in that selection.';return}
 for(var n=0;n<files.length;n++){
  var f=files[n];$('status').textContent='Checking photo '+(n+1)+' of '+files.length+(isHeic(f)?' (HEIC can take a few seconds)':'')+'…';
  var row=el('div','','row'),im=el('img'),d=el('div');im.alt='';row.appendChild(im);row.appendChild(d);d.appendChild(el('div',f.name,'n'));$('res').appendChild(row);var p=null;
  try{var r=inspect(new Uint8Array(await f.arrayBuffer())),v=verdict(r);p=await open(f);if(me!==run)return;
   var s=el('strong',v[1]);s.style.color=v[0]==='bad'?'#b42318':v[0]==='warn'?'#b54708':'var(--accent)';d.appendChild(s);d.appendChild(el('p',v[2]));cnt[v[0]]++;
   if(r.cred&&!r.ai.length)d.appendChild(el('p','This file also has Content Credentials, a signed history some cameras and apps add. They don\'t mention AI in a way this checker can read.'));
   if(Math.min(p.w,p.h)<2000)d.appendChild(el('p','It\'s '+p.w+'×'+p.h+' px. Etsy recommends at least 2000 px on both sides, so use a larger original if you have one.'));
   if(v[0]==='bad'){var t=document.createElement('canvas'),z=144/Math.max(p.w,p.h);t.width=Math.max(1,p.w*z);t.height=Math.max(1,p.h*z);t.getContext('2d').drawImage(p.s,0,0,t.width,t.height);im.src=t.toDataURL('image/jpeg',.8)}
   else if(made<FREE_LIMIT||isPro()){var o=await copy(p);if(me!==run)return;made++;var b=f.name.replace(/\.[^.]+$/,'')||'photo',nm=b,k=2;while(used[nm.toLowerCase()])nm=b+'-'+k++;used[nm.toLowerCase()]=1;
    var u=URL.createObjectURL(o.b);items.push({n:nm+'-etsy.jpg',b:o.b,u:u});im.src=u;var a=el('a','Download Etsy-ready copy');a.href=u;a.download=nm+'-etsy.jpg';d.appendChild(a);d.appendChild(document.createTextNode(' ('+o.W+'×'+o.H+', '+kb(o.b.size)+(o.b.size>1e6?', over 1 MB':'')+')'))}
   else{var g=el('a','Go Pro for copies of more than 10 photos');g.href='/pricing';d.appendChild(g)}
  }catch(e){if(me!==run)return;failed++;d.appendChild(el('p',e.message))}finally{if(p)p.done()}
 }
 $('zip').disabled=!items.length;
 $('status').textContent='Checked '+(files.length-failed)+' photo(s): '+cnt.ok+' look like camera files, '+cnt.warn+' to look at, '+cnt.bad+' with an AI label.'+(failed?' '+failed+' could not be opened.':'')}
$('zip').onclick=async function(){if(!isPro()){location.href='/pricing';return}var z=new JSZip();items.forEach(function(o){z.file(o.n,o.b)});var b=await z.generateAsync({type:'blob',compression:'STORE'}),a=document.createElement('a');a.href=URL.createObjectURL(b);a.download='etsy-unedited-photos.zip';a.click()};
})();
</script>
"""
guides["etsy-unedited-photo"]=("Etsy Unedited Photo Rule 2026: Free Photo Checker", "Etsy now requires one unedited photo per listing. Check your photos for AI and editing traces, see which edits are allowed, and crop or resize without AI. Free.", "legal", UNEDIT.replace('Your photos stay in your browser.</p>', 'Your photos stay in your browser. <a href="/etsy-unbearbeitetes-foto" hreflang="de" lang="de">Auf Deutsch</a></p>', 1))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import unedit_de as _ud
guides[_ud.SLUG]=(_ud.TITLE, _ud.DESC, "legal", _ud.build(UNEDIT))
AFFIL = r"""
<h1>Earn 40% as a ShopPhoto Kit partner</h1>
<p class="lead">Do you write, film or teach for people who sell on Etsy, Amazon, Shopify or eBay? Share your link to ShopPhoto Kit and earn $7.60 on every $19 Pro sale it brings in.</p>
<p class="note" data-offer hidden>Through December 31, 2026, Pro sells for $9 with our year-end code. A sale at that price pays $3.60.</p>
<div class="card">
<p><a class="btn" href="https://affiliates.creem.io/join/shopphotokit" rel="nofollow">Apply to join</a></p>
<p class="note">It's free. We read each application before approving it.</p>
</div>
<h2>How it works</h2>
<ol>
<li>Apply with your email or Google account through Creem, our payment provider.</li>
<li>Once approved, you get a personal link to ShopPhoto Kit.</li>
<li>When someone clicks it and buys Pro within 60 days in the same browser, you earn 40% of the sale.</li>
<li>Creem tracks sales and pays you. It checks your identity first, and pays out once you've earned at least $50.</li>
</ol>
<h2 id="terms">Program terms</h2>
<div class="tablewrap"><table style="min-width:0">
<tr><th>Commission</th><td>40% of each Pro sale, paid once per sale. Pro is a one-time purchase, so there are no renewals.</td></tr>
<tr><th>Attribution</th><td>A cookie set when someone clicks your personal link. It lasts 60 days and works in the browser where they clicked.</td></tr>
<tr><th>Payout minimum</th><td>$50 available balance, which is about seven sales at $19.</td></tr>
<tr><th>Payout dates</th><td>The 1st and 15th of each month, after a hold of 7 to 12 days on each commission.</td></tr>
<tr><th>Payout methods</th><td>Bank transfer ($7 or 1%, whichever is higher) or USDC on Polygon (2%). Creem charges these fees, not us.</td></tr>
<tr><th>Identity check</th><td>Creem asks for a government ID and a selfie before your first payout.</td></tr>
<tr><th>Your dashboard</th><td>Clicks, customers, conversion rate, revenue and commissions.</td></tr>
<tr><th>Refunds</th><td>No commission on refunded orders. Buyers have 14 days to ask for a refund.</td></tr>
</table></div>
<p class="note">Payout rules are set by Creem and were last checked in December 2026. <a href="https://docs.creem.io/features/affiliate-program">See Creem's affiliate documentation</a>.</p>
<h2>What you'd be recommending</h2>
<p>ShopPhoto Kit is a set of photo and listing tools that run in the browser. Every tool has a free version, so your readers can get something useful without paying. Pro is a one-time $19 for unlimited batches and ZIP downloads.</p>
<ul>
<li><a href="/etsy-unedited-photo">Etsy unedited photo checker</a>, for Etsy's new listing photo rule</li>
<li><a href="/multi-marketplace-photos">All marketplaces at once</a>, one batch resized for Etsy, Amazon, Shopify and eBay</li>
<li><a href="/square-white-background">White background tool</a>, for Amazon main images</li>
<li><a href="/etsy-fee-calculator">Etsy</a>, <a href="/ebay-fee-calculator">eBay</a> and <a href="/shopify-fee-calculator">Shopify</a> fee calculators</li>
</ul>
<h2>Rules</h2>
<ul>
<li>Tell your audience that you earn a commission.</li>
<li>Say only what's true about the tools. Don't promise that a photo will pass a marketplace's checks.</li>
<li>No spam, fake reviews, or ads that use our name or a marketplace's name as a keyword.</li>
<li>No commission on your own purchase or on refunded orders.</li>
</ul>
<p>Questions, or need a screenshot or a Pro key to test? Email <a href="mailto:13553051405@163.com">13553051405@163.com</a>.</p>
"""
guides["affiliates"]=("Affiliate Program: Earn 40%", "Join the ShopPhoto Kit affiliate program and earn 40% of every Pro sale you refer. For blogs, newsletters and channels that help online sellers.", "legal", AFFIL)
# ---- Chinese page: tool, price, purchase and activation on one page. Reuses the MULTI script with translated strings.
ZH_JS = MULTI[MULTI.index("<style>.mk{"):]
for _a,_b in [
 ("' photo(s) selected.'","' 张照片已选。'"),
 ("' The free version processes the first '+FREE_LIMIT+'. <a href=\"/pricing\">Go Pro</a> for unlimited.'","' 免费版处理前 '+FREE_LIMIT+' 张，<a href=\"#pro\">Pro 版</a>不限张数。'"),
 ("'Could not load the HEIC decoder. Check your connection and try again.'","'HEIC 解码组件没加载出来，请检查网络后重试'"),
 ("'this file could not be opened'","'文件打不开'"),
 ("'this HEIC file could not be decoded'","'这个 HEIC 文件无法解码'"),
 ("'Working on photo '+(n+1)+' of '+batch.length+(isHeic(f)?' (HEIC can take a few seconds)':'')+'…'","'正在处理第 '+(n+1)+' / '+batch.length+' 张'+(isHeic(f)?'（HEIC 要多等几秒）':'')+'…'"),
 ("'Download '+f.name+' for '+LABEL[ks[j]]","'下载 '+f.name+' 的 '+LABEL[ks[j]]+' 版'"),
 ("'Done: '+ok+' photo(s) × '+ks.length+' marketplace(s) = '+outputs.length+' files.'","'完成：'+ok+' 张照片 × '+ks.length+' 个平台 = '+outputs.length+' 个文件。'"),
 ("' Download them all as one ZIP, or pick single files below.'","'可以打包下载，也可以在下面单张下载。'"),
 ("' Download each one below, or <a href=\"/pricing\">go Pro</a> to get every folder in one ZIP.'","'可以在下面逐张下载；<a href=\"#pro\">Pro 版</a>可以一次打包，按平台分好文件夹。'"),
 ("'Skipped: '+bad.join('; ')+'.'","'已跳过：'+bad.join('；')+'。'"),
 ("'Enlarged for at least one marketplace, so check sharpness: '+soft.join(', ')+'.'","'原图偏小、被放大过，请检查清晰度：'+soft.join('、')+'。'"),
 ("'Still over 1 MB for Etsy: '+over.join(', ')+'.'","'Etsy 版仍超过 1 MB：'+over.join('、')+'。'"),
 ("location.href='/pricing';return","document.getElementById('pro').scrollIntoView({behavior:'smooth'});return"),
 ("'Building the ZIP…'","'正在打包…'"),
 ("'ZIP ready: '+outputs.length+' files, '+kb(b.size)+'.'","'已打包：'+outputs.length+' 个文件，'+kb(b.size)+'。'"),
]:
    assert ZH_JS.count(_a)==1, _a
    ZH_JS = ZH_JS.replace(_a,_b)
ZH = r"""
<h1>一批商品图，一次做好四个平台的尺寸</h1>
<p class="lead">同一款产品在亚马逊、Etsy、Shopify、eBay 都卖？照片拖进来一次，每个平台各得一套尺寸合适的图，按文件夹分好。图片只在你的浏览器里处理，不会上传。</p>
<div class="card">
<div id="drop" class="drop" tabindex="0" role="button">把商品图拖到这里，或点击选择（JPG、PNG、WebP、HEIC）</div>
<input id="file" type="file" accept="image/*,.heic,.heif" multiple hidden>
<fieldset style="border:0;padding:0;margin:18px 0 0"><legend class="note" style="padding:0">要做哪些平台</legend>
<div class="mk" id="mk">
<label><input type="checkbox" value="amazon" checked> <span><strong>亚马逊</strong><br>2000×2000，白色补边</span></label>
<label><input type="checkbox" value="etsy" checked> <span><strong>Etsy</strong><br>2000×2000，1 MB 以内</span></label>
<label><input type="checkbox" value="shopify" checked> <span><strong>Shopify</strong><br>2048×2048</span></label>
<label><input type="checkbox" value="ebay" checked> <span><strong>eBay</strong><br>长边 1600，不补边</span></label>
<label><input type="checkbox" value="instagram"> <span><strong>Instagram</strong><br>1080×1350 竖图</span></label>
</div></fieldset>
<div class="controls">
<div><label for="mode">照片不是正方形时</label><select id="mode"><option value="pad">保留整张，四周补边</option><option value="cover">填满画面，裁掉边缘</option></select></div>
<div><label for="shape">Etsy 图片形状</label><select id="shape"><option value="sq">正方形 2000×2000</option><option value="land">横图 4:3，2668×2000</option></select></div>
<div><label for="bg">补边颜色（亚马逊固定白色）</label><select id="bg"><option value="#ffffff">白色</option><option value="#f5f5f5">浅灰</option><option value="#000000">黑色</option></select></div>
<div><label for="base">文件名（可不填，建议英文）</label><input id="base" type="text" maxlength="60" placeholder="例如 blue ceramic mug"></div>
</div>
<p><button id="run" class="btn" disabled>生成全部尺寸</button> <button id="zip" class="btn secondary" disabled>打包下载（Pro）</button></p>
<p id="status" class="note" aria-live="polite"></p>
<p id="warns" class="note warn"></p>
<div id="res"></div>
</div>
<p class="note">免费版每批 10 张，逐张下载，不用注册，没有水印。</p>
<p><img src="/sample-sets.webp" width="1600" height="640" alt="一张商品图生成 Etsy、亚马逊、Shopify、eBay 四个文件夹" style="width:100%;height:auto;border-radius:10px"></p>
<p class="note">示意图：每张照片都会得到这样一套。</p>
<h2 id="pro">Pro 版</h2>
<div class="card"><div class="price" id="price">$19 <span class="note" style="font-weight:400">一次买断，不是订阅</span></div>
<ul><li>每批张数不限，整个款式一次做完</li><li>打包成一个 ZIP，按平台分好文件夹</li><li>全站工具通用：压缩、水印、白底、改文件名、HEIC 转 JPG，包括以后新增的</li></ul>
<p><a class="btn" id="buy" href="https://www.creem.io/product/prod_6rYt5t8qH9je714pVt8z6k">购买 Pro – $19</a></p>
<p><strong>14 天内不满意可以退款。</strong>发邮件到 <a href="mailto:13553051405@163.com">13553051405@163.com</a> 即可，中文沟通，见<a href="/refund">退款政策</a>。</p>
<p class="note">付款由海外收款平台 Creem 处理，支持支付宝和国际信用卡，具体以付款页显示的为准。账单地址的国家选 China。付款页上的商家名 chuangjiyuan 就是我们。付款后页面会直接显示激活码，同时发到你的邮箱。</p></div>
<h2 id="activate">激活 Pro</h2>
<div class="card"><label for="key">把激活码粘贴到这里</label><input id="key" type="text" autocomplete="off" placeholder="XXXXX-XXXXX-XXXXX-XXXXX">
<p><button id="go" class="btn">激活</button></p><p id="msg" class="note" aria-live="polite"></p></div>
<p>标题也要改？亚马逊标题现在限 75 字符，<a href="/zh-catalog">整店标题改写正在免费试用</a>。</p>
<h2>常见问题</h2>
<p><strong>会帮我抠图、换白底吗？</strong> 不会抠图。亚马逊主图要求产品背后也是纯白，本页只保证补的边是纯白。底色只是略灰的，可以先用<a href="/square-white-background">白底工具</a>（英文页面）处理。</p>
<p><strong>原图很小怎么办？</strong> 尺寸能放大，但细节补不出来。被放大的照片会单独列出来，方便你决定要不要重拍。</p>
<p><strong>图片会泄露吗？</strong> 图片不离开你的电脑，我们看不到也不保存。</p>
<p><strong>换电脑或浏览器怎么办？</strong> Pro 在你输入激活码的那个浏览器里生效。要换设备，发邮件给我们处理。</p>
<p class="note">尺寸规则核对于 2026 年 12 月，来源见各平台指南（英文）：<a href="/amazon-image-requirements">亚马逊</a>、<a href="/etsy-image-size">Etsy</a>、<a href="/shopify-image-size">Shopify</a>、<a href="/ebay-photo-size">eBay</a>。HEIC 解码使用 heic-to 和 libheif（LGPL-3.0），见<a href="/vendor/LICENSES.txt">许可说明</a>。</p>
<script>
(function(){var P='prod_6rYt5t8qH9je714pVt8z6k',m=function(t){document.getElementById('msg').textContent=t};
try{if(localStorage.getItem('spk_pro')==='1')m('这个浏览器已经激活 Pro。')}catch(e){}
document.getElementById('go').onclick=async function(){var k=document.getElementById('key').value.trim();if(!k)return m('请先粘贴激活码。');m('正在验证…');
try{var r=await fetch('https://api.creem.io/v1/client/licenses/activate',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({key:k,instance_name:'browser-'+Math.random().toString(36).slice(2,10)})});
if(r.status===404)return m('没有找到这个激活码，请检查后重试。');if(!r.ok)return m('暂时无法验证（错误 '+r.status+'），请一分钟后再试。');
var d=await r.json();if(d.product_id!==P||d.status!=='active')return m('这个激活码不是有效的 ShopPhoto Kit Pro 激活码。');
localStorage.setItem('spk_pro','1');localStorage.setItem('spk_key',k);if(d.instance&&d.instance.id)localStorage.setItem('spk_instance',d.instance.id);
m('Pro 已激活，正在刷新页面…');setTimeout(function(){location.hash='';location.reload()},1200)}catch(e){m('连不上验证服务器，请检查网络后重试。')}}})();
</script>
""" + ZH_JS
guides["zh"]=("跨境卖家商品图批量改尺寸：亚马逊、Etsy、Shopify、eBay", "商品图拖进来一次，自动生成亚马逊、Etsy、Shopify、eBay 各平台尺寸，按文件夹分好。浏览器内处理，图片不上传，免费试用，不用注册。", "legal", ZH)
# ---- German, French and Spanish pages: same tool, price, purchase and activation on one page.
_SRC = [_a for _a in [
 "' photo(s) selected.'","' The free version processes the first '+FREE_LIMIT+'. <a href=\"/pricing\">Go Pro</a> for unlimited.'",
 "'Could not load the HEIC decoder. Check your connection and try again.'","'this file could not be opened'","'this HEIC file could not be decoded'",
 "'Working on photo '+(n+1)+' of '+batch.length+(isHeic(f)?' (HEIC can take a few seconds)':'')+'…'","'Download '+f.name+' for '+LABEL[ks[j]]",
 "'Done: '+ok+' photo(s) × '+ks.length+' marketplace(s) = '+outputs.length+' files.'","' Download them all as one ZIP, or pick single files below.'",
 "' Download each one below, or <a href=\"/pricing\">go Pro</a> to get every folder in one ZIP.'","'Skipped: '+bad.join('; ')+'.'",
 "'Enlarged for at least one marketplace, so check sharpness: '+soft.join(', ')+'.'","'Still over 1 MB for Etsy: '+over.join(', ')+'.'",
 "location.href='/pricing';return","'Building the ZIP…'","'ZIP ready: '+outputs.length+' files, '+kb(b.size)+'.'"]]
_GO = "document.getElementById('pro').scrollIntoView({behavior:'smooth'});return"
_JS = {
"de":["' Foto(s) ausgewählt.'","' Die kostenlose Version verarbeitet die ersten '+FREE_LIMIT+'. Mit <a href=\"#pro\">Pro</a> gibt es kein Limit.'","'Der HEIC-Decoder konnte nicht geladen werden. Prüfe deine Verbindung und versuche es noch einmal.'","'Datei lässt sich nicht öffnen'","'HEIC-Datei lässt sich nicht lesen'",
 "'Foto '+(n+1)+' von '+batch.length+' wird bearbeitet'+(isHeic(f)?' (HEIC dauert ein paar Sekunden)':'')+'…'","f.name+' für '+LABEL[ks[j]]+' herunterladen'","'Fertig: '+ok+' Foto(s) × '+ks.length+' Marktplätze = '+outputs.length+' Dateien.'","' Lade alles als eine ZIP-Datei herunter oder wähle unten einzelne Dateien.'",
 "' Lade sie unten einzeln herunter. Mit <a href=\"#pro\">Pro</a> bekommst du alle Ordner in einer ZIP-Datei.'","'Übersprungen: '+bad.join('; ')+'.'","'Für mindestens einen Marktplatz vergrößert, bitte Schärfe prüfen: '+soft.join(', ')+'.'","'Für Etsy noch über 1 MB: '+over.join(', ')+'.'",_GO,"'ZIP-Datei wird erstellt…'","'ZIP-Datei fertig: '+outputs.length+' Dateien, '+kb(b.size)+'.'"],
"fr":["' photo(s) sélectionnée(s).'","' La version gratuite traite les '+FREE_LIMIT+' premières. Avec <a href=\"#pro\">Pro</a>, il n’y a pas de limite.'","'Le décodeur HEIC n’a pas pu être chargé. Vérifiez votre connexion et réessayez.'","'impossible d’ouvrir ce fichier'","'impossible de lire ce fichier HEIC'",
 "'Photo '+(n+1)+' sur '+batch.length+' en cours'+(isHeic(f)?' (HEIC : quelques secondes)':'')+'…'","'Télécharger '+f.name+' pour '+LABEL[ks[j]]","'Terminé : '+ok+' photo(s) × '+ks.length+' plateforme(s) = '+outputs.length+' fichiers.'","' Téléchargez tout dans un seul ZIP ou choisissez des fichiers ci-dessous.'",
 "' Téléchargez-les un par un ci-dessous. Avec <a href=\"#pro\">Pro</a>, tous les dossiers sont dans un seul ZIP.'","'Ignorées : '+bad.join(' ; ')+'.'","'Agrandies pour au moins une plateforme, vérifiez la netteté : '+soft.join(', ')+'.'","'Encore plus de 1 Mo pour Etsy : '+over.join(', ')+'.'",_GO,"'Création du ZIP…'","'ZIP prêt : '+outputs.length+' fichiers, '+kb(b.size)+'.'"],
"es":["' foto(s) seleccionada(s).'","' La versión gratis procesa las primeras '+FREE_LIMIT+'. Con <a href=\"#pro\">Pro</a> no hay límite.'","'No se pudo cargar el lector de HEIC. Revisa tu conexión e inténtalo de nuevo.'","'no se pudo abrir este archivo'","'no se pudo leer este archivo HEIC'",
 "'Procesando foto '+(n+1)+' de '+batch.length+(isHeic(f)?' (HEIC tarda unos segundos)':'')+'…'","'Descargar '+f.name+' para '+LABEL[ks[j]]","'Listo: '+ok+' foto(s) × '+ks.length+' tienda(s) = '+outputs.length+' archivos.'","' Descarga todo en un solo ZIP o elige archivos sueltos abajo.'",
 "' Descárgalos uno a uno abajo. Con <a href=\"#pro\">Pro</a> tienes todas las carpetas en un solo ZIP.'","'Omitidas: '+bad.join('; ')+'.'","'Ampliadas para al menos una tienda, revisa la nitidez: '+soft.join(', ')+'.'","'Aún pasan de 1 MB para Etsy: '+over.join(', ')+'.'",_GO,"'Creando el ZIP…'","'ZIP listo: '+outputs.length+' archivos, '+kb(b.size)+'.'"],
}
_T = {
"de":dict(title="Produktfotos für Etsy, eBay und Amazon anpassen",desc="Produktfotos einmal hochziehen und passende Größen für Etsy, eBay, Amazon und Shopify erhalten. Läuft im Browser, ohne Upload und ohne Anmeldung.",
 h1="Produktfotos für alle Marktplätze auf einmal anpassen",lead="Du verkaufst dasselbe Produkt bei Etsy, eBay, Amazon oder Shopify? Zieh deine Fotos einmal hierher und du bekommst für jeden Marktplatz einen Satz in der passenden Größe, nach Ordnern sortiert. Die Fotos werden in deinem Browser verarbeitet und nie hochgeladen.",
 drop="Produktfotos hier ablegen oder zum Auswählen klicken (JPG, PNG, WebP, HEIC)",sets="Größen erstellen für",etsy="2000×2000, unter 1 MB",amazon="2000×2000, weiße Ränder",ebay="1600 px lange Seite, ohne Ränder",insta="1080×1350 Hochformat",
 mode="Nicht quadratische Fotos",pad="Ganzes Foto behalten, Ränder füllen",cover="Fläche füllen, Ränder abschneiden",shape="Format für Etsy",sq="Quadratisch 2000×2000",land="Querformat 4:3, 2668×2000",bg="Randfarbe (Amazon immer weiß)",c1="Weiß",c2="Hellgrau",c3="Schwarz",base="Produktname für die Dateien (optional)",ph="z. B. blaue Keramiktasse",
 run="Alle Größen erstellen",zip="Alle Ordner als ZIP (Pro)",free="Kostenlos: bis zu 10 Fotos pro Durchgang, einzeln herunterladen, ohne Anmeldung und ohne Wasserzeichen.",alt="Ein Produktfoto wird zu vier Ordnern: Etsy, Amazon, Shopify und eBay",cap="Beispielbild. Jedes deiner Fotos bekommt denselben Satz.",
 sizesh="Welche Größe braucht welcher Marktplatz?",th=("Marktplatz","Größe","Warum"),r=("Etsy empfiehlt mindestens 2000 px auf beiden Seiten. Dateien über 1 MB laden bei langsamer Verbindung manchmal nicht vollständig.","Über 1000 px funktioniert der Zoom. Hinzugefügte Ränder sind reinweiß, passend zur Regel für das Hauptbild.","Üblich für scharfen Zoom. Gleiche Formate halten dein Produktraster ruhig.","eBay empfiehlt rund 1600 px und erlaubt keine Rahmen, deshalb kommen keine Ränder dazu."),long="1600 px lange Seite, Originalformat",
 once="einmalig, kein Abo",pros=("Beliebig viele Fotos pro Durchgang","Eine ZIP-Datei mit einem Ordner pro Marktplatz","Gilt für alle Tools auf dieser Website: komprimieren, Wasserzeichen, weißer Hintergrund, umbenennen, HEIC zu JPG"),buy="Pro kaufen",
 refund='<strong>14 Tage Geld zurück.</strong> Schreib an {m}. Wir antworten auf Englisch. Es gilt die <a href="/refund">Rückerstattungsregelung</a> (Englisch).',pay="Die Zahlung läuft über Creem. Als Händler steht dort chuangjiyuan, das sind wir. Den Schlüssel siehst du direkt nach dem Kauf, und er kommt per E-Mail.",
 act="Pro aktivieren",keyl="Schlüssel hier einfügen",go="Aktivieren",faq="Häufige Fragen",q=(("Entfernt das Tool den Hintergrund?","Nein. Amazon verlangt beim Hauptbild auch hinter dem Produkt reines Weiß, hier sind nur die hinzugefügten Ränder reinweiß. Bei leicht grauem Hintergrund hilft das <a href=\"/square-white-background\">Tool für weißen Hintergrund</a> (Englisch)."),("Was passiert mit kleinen Fotos?","Sie werden vergrößert, aber fehlende Details kommen nicht zurück. Das Tool nennt dir die betroffenen Fotos, damit du sie neu aufnehmen kannst."),("Sieht jemand meine Fotos?","Nein. Sie bleiben auf deinem Gerät."),("Gilt Pro auf mehreren Geräten?","Pro gilt in dem Browser, in dem du den Schlüssel eingibst. Für einen Gerätewechsel schreib uns.")),
 src="Größenregeln zuletzt im Dezember 2026 geprüft. Quellen stehen in den englischen Anleitungen:",heic="HEIC wird mit heic-to und libheif (LGPL-3.0) gelesen, siehe",lic="Lizenzen",
 m=("Pro ist in diesem Browser bereits aktiv.","Bitte zuerst den Schlüssel einfügen.","Wird geprüft…","Dieser Schlüssel wurde nicht gefunden. Bitte prüfen und noch einmal versuchen.","Prüfung gerade nicht möglich (Fehler ",") . Bitte in einer Minute noch einmal versuchen.","Das ist kein gültiger Schlüssel für ShopPhoto Kit Pro.","Pro ist aktiv. Die Seite wird neu geladen…","Der Prüfserver ist nicht erreichbar. Bitte Verbindung prüfen und noch einmal versuchen."),
 nav=("Preis","Aktivieren"),foot=("Nutzungsbedingungen","Datenschutz","Rückerstattung","Alle Tools (Englisch)","Kontakt")),
"fr":dict(title="Redimensionner ses photos pour Etsy, eBay et Amazon",desc="Déposez vos photos produit une seule fois et obtenez les bonnes tailles pour Etsy, eBay, Amazon et Shopify. Dans le navigateur, sans envoi ni inscription.",
 h1="Redimensionnez vos photos produit pour toutes les plateformes",lead="Vous vendez le même produit sur Etsy, Amazon, Shopify ou eBay ? Déposez vos photos une fois et obtenez pour chaque plateforme un jeu à la bonne taille, classé par dossier. Vos photos sont traitées dans votre navigateur et ne sont jamais envoyées.",
 drop="Déposez vos photos ici ou cliquez pour les choisir (JPG, PNG, WebP, HEIC)",sets="Créer un jeu pour",etsy="2000×2000, moins de 1 Mo",amazon="2000×2000, bords blancs",ebay="1600 px côté long, sans bords",insta="1080×1350 portrait",
 mode="Photos non carrées",pad="Garder toute la photo, remplir les bords",cover="Remplir le cadre, rogner les bords",shape="Format pour Etsy",sq="Carré 2000×2000",land="Paysage 4:3, 2668×2000",bg="Couleur des bords (Amazon toujours blanc)",c1="Blanc",c2="Gris clair",c3="Noir",base="Nom du produit pour les fichiers (facultatif)",ph="ex. tasse en céramique bleue",
 run="Créer tous les formats",zip="Tous les dossiers en ZIP (Pro)",free="Gratuit : jusqu’à 10 photos par lot, à télécharger une par une, sans inscription ni filigrane.",alt="Une photo produit devient quatre dossiers : Etsy, Amazon, Shopify et eBay",cap="Image d’exemple. Chaque photo reçoit le même jeu.",
 sizesh="Quelle taille pour quelle plateforme ?",th=("Plateforme","Taille","Pourquoi"),r=("Etsy recommande au moins 2000 px sur les deux côtés. Au-delà de 1 Mo, l’envoi peut échouer sur une connexion lente.","Au-dessus de 1000 px, le zoom fonctionne. Les bords ajoutés sont en blanc pur, comme l’exige l’image principale.","Taille courante pour un zoom net. Des formats identiques gardent votre grille régulière.","eBay recommande environ 1600 px et interdit les bordures, donc aucun bord n’est ajouté."),long="1600 px côté long, format d’origine",
 once="une seule fois, sans abonnement",pros=("Nombre de photos illimité par lot","Un seul ZIP avec un dossier par plateforme","Valable pour tous les outils du site : compression, filigrane, fond blanc, renommage, HEIC vers JPG"),buy="Acheter Pro",
 refund='<strong>Remboursement sous 14 jours.</strong> Écrivez à {m}. Nous répondons en anglais. Voir la <a href="/refund">politique de remboursement</a> (en anglais).',pay="Le paiement passe par Creem. Le vendeur affiché, chuangjiyuan, c’est nous. Votre clé s’affiche juste après l’achat et arrive aussi par e-mail.",
 act="Activer Pro",keyl="Collez votre clé ici",go="Activer",faq="Questions fréquentes",q=(("L’outil supprime-t-il l’arrière-plan ?","Non. Pour l’image principale, Amazon exige aussi un blanc pur derrière le produit ; ici, seuls les bords ajoutés sont en blanc pur. Si votre fond est légèrement gris, essayez l’<a href=\"/square-white-background\">outil fond blanc</a> (en anglais)."),("Et si ma photo est petite ?","Elle sera agrandie, mais les détails manquants ne reviennent pas. L’outil vous indique les photos concernées pour que vous puissiez les refaire."),("Quelqu’un voit-il mes photos ?","Non. Elles restent sur votre appareil."),("Pro marche-t-il sur plusieurs appareils ?","Pro est actif dans le navigateur où vous saisissez la clé. Pour changer d’appareil, écrivez-nous.")),
 src="Règles de taille vérifiées en décembre 2026. Les sources figurent dans les guides en anglais :",heic="La lecture HEIC utilise heic-to et libheif (LGPL-3.0), voir les",lic="licences",
 m=("Pro est déjà actif dans ce navigateur.","Collez d’abord votre clé.","Vérification…","Clé introuvable. Vérifiez-la et réessayez.","Vérification impossible pour le moment (erreur ","). Réessayez dans une minute.","Ce n’est pas une clé ShopPhoto Kit Pro valide.","Pro est actif. La page se recharge…","Le serveur de vérification est injoignable. Vérifiez votre connexion et réessayez."),
 nav=("Prix","Activer"),foot=("Conditions","Confidentialité","Remboursement","Tous les outils (en anglais)","Contact")),
"es":dict(title="Ajustar fotos de producto para Etsy, eBay y Amazon",desc="Arrastra tus fotos una sola vez y obtén los tamaños correctos para Etsy, Amazon, eBay y Shopify. Funciona en el navegador, sin subir nada y sin registro.",
 h1="Ajusta tus fotos de producto para todas las tiendas a la vez",lead="¿Vendes el mismo producto en Etsy, Amazon, Shopify o eBay? Arrastra tus fotos una vez y obtén un juego con el tamaño correcto para cada tienda, ordenado en carpetas. Las fotos se procesan en tu navegador y nunca se suben.",
 drop="Suelta tus fotos aquí o haz clic para elegirlas (JPG, PNG, WebP, HEIC)",sets="Crear tamaños para",etsy="2000×2000, menos de 1 MB",amazon="2000×2000, bordes blancos",ebay="1600 px lado largo, sin bordes",insta="1080×1350 vertical",
 mode="Fotos que no son cuadradas",pad="Mantener la foto entera y rellenar bordes",cover="Llenar el marco y recortar bordes",shape="Formato para Etsy",sq="Cuadrado 2000×2000",land="Horizontal 4:3, 2668×2000",bg="Color de los bordes (Amazon siempre blanco)",c1="Blanco",c2="Gris claro",c3="Negro",base="Nombre del producto para los archivos (opcional)",ph="p. ej. taza de cerámica azul",
 run="Crear todos los tamaños",zip="Todas las carpetas en ZIP (Pro)",free="Gratis: hasta 10 fotos por lote, descargadas una a una, sin registro y sin marca de agua.",alt="Una foto de producto se convierte en cuatro carpetas: Etsy, Amazon, Shopify y eBay",cap="Imagen de ejemplo. Cada foto recibe el mismo juego.",
 sizesh="¿Qué tamaño pide cada tienda?",th=("Tienda","Tamaño","Por qué"),r=("Etsy recomienda al menos 2000 px en ambos lados. Con más de 1 MB, la subida puede fallar en conexiones lentas.","Por encima de 1000 px funciona el zoom. Los bordes añadidos son blanco puro, como pide la imagen principal.","Tamaño habitual para un zoom nítido. Las formas iguales mantienen ordenada la cuadrícula.","eBay recomienda unos 1600 px y no permite marcos, así que no se añaden bordes."),long="1600 px lado largo, forma original",
 once="un solo pago, sin suscripción",pros=("Fotos ilimitadas por lote","Un solo ZIP con una carpeta por tienda","Vale para todas las herramientas del sitio: comprimir, marca de agua, fondo blanco, renombrar, HEIC a JPG"),buy="Comprar Pro",
 refund='<strong>Reembolso en 14 días.</strong> Escribe a {m}. Respondemos en inglés. Consulta la <a href="/refund">política de reembolso</a> (en inglés).',pay="El pago se hace con Creem. El vendedor que aparece, chuangjiyuan, somos nosotros. Verás tu clave justo después de comprar y también llegará por correo.",
 act="Activar Pro",keyl="Pega tu clave aquí",go="Activar",faq="Preguntas frecuentes",q=(("¿Quita el fondo?","No. En la imagen principal, Amazon también exige blanco puro detrás del producto; aquí solo los bordes añadidos son blanco puro. Si tu fondo es algo gris, prueba la <a href=\"/square-white-background\">herramienta de fondo blanco</a> (en inglés)."),("¿Y si mi foto es pequeña?","Se amplía, pero no recupera detalle. La herramienta te dice qué fotos son para que puedas repetirlas."),("¿Alguien ve mis fotos?","No. Se quedan en tu equipo."),("¿Sirve Pro en varios equipos?","Pro queda activo en el navegador donde introduces la clave. Si cambias de equipo, escríbenos.")),
 src="Reglas de tamaño revisadas en diciembre de 2026. Las fuentes están en las guías en inglés:",heic="El formato HEIC se lee con heic-to y libheif (LGPL-3.0); consulta las",lic="licencias",
 m=("Pro ya está activo en este navegador.","Pega primero tu clave.","Comprobando…","No encontramos esa clave. Revísala e inténtalo de nuevo.","No se puede comprobar ahora (error ","). Inténtalo dentro de un minuto.","Esta clave no es válida para ShopPhoto Kit Pro.","Pro está activo. La página se recarga…","No hay conexión con el servidor. Revisa tu conexión e inténtalo de nuevo."),
 nav=("Precio","Activar"),foot=("Condiciones","Privacidad","Reembolsos","Todas las herramientas (en inglés)","Contacto")),
}
_T["de"]["m"]=tuple(x.replace(") . ","). ") for x in _T["de"]["m"])
LOCALES = {"zh":"zh-CN","de":"de","fr":"fr","es":"es"}
def loc_page(l):
    t=_T[l]; js=MULTI[MULTI.index("<style>.mk{"):]
    assert len(_JS[l])==len(_SRC)
    for a,b in zip(_SRC,_JS[l]):
        assert js.count(a)==1,a
        js=js.replace(a,b)
    opt=lambda v,n,s,c="":f'<label><input type="checkbox" value="{v}"{c}> <span><strong>{n}</strong><br>{s}</span></label>'
    k=" checked"; mail=f'<a href="mailto:{EMAIL}">{EMAIL}</a>'
    rows=[("etsy-image-size","Etsy",t["sq"].split()[-1]+" / 2668×2000",t["r"][0]),("amazon-image-requirements","Amazon","2000×2000",t["r"][1]),("shopify-image-size","Shopify","2048×2048",t["r"][2]),("ebay-photo-size","eBay",t["long"],t["r"][3])]
    m=[x.replace("'","\\'") for x in t["m"]]
    act=ZH[ZH.index("<script>"):ZH.index("</script>")+9]
    for a,b in zip(["这个浏览器已经激活 Pro。","请先粘贴激活码。","正在验证…","没有找到这个激活码，请检查后重试。","暂时无法验证（错误 ","），请一分钟后再试。","这个激活码不是有效的 ShopPhoto Kit Pro 激活码。","Pro 已激活，正在刷新页面…","连不上验证服务器，请检查网络后重试。"],m):
        assert act.count(a)==1,a
        act=act.replace(a,b)
    return (f'<h1>{t["h1"]}</h1>\n<p class="lead">{t["lead"]}</p>\n<div class="card">\n<div id="drop" class="drop" tabindex="0" role="button">{t["drop"]}</div>\n<input id="file" type="file" accept="image/*,.heic,.heif" multiple hidden>\n'
     f'<fieldset style="border:0;padding:0;margin:18px 0 0"><legend class="note" style="padding:0">{t["sets"]}</legend>\n<div class="mk" id="mk">\n'
     +"\n".join([opt("etsy","Etsy",t["etsy"],k),opt("amazon","Amazon",t["amazon"],k),opt("shopify","Shopify","2048×2048",k),opt("ebay","eBay",t["ebay"],k),opt("instagram","Instagram",t["insta"])])+
     f'\n</div></fieldset>\n<div class="controls">\n<div><label for="mode">{t["mode"]}</label><select id="mode"><option value="pad">{t["pad"]}</option><option value="cover">{t["cover"]}</option></select></div>\n'
     f'<div><label for="shape">{t["shape"]}</label><select id="shape"><option value="sq">{t["sq"]}</option><option value="land">{t["land"]}</option></select></div>\n'
     f'<div><label for="bg">{t["bg"]}</label><select id="bg"><option value="#ffffff">{t["c1"]}</option><option value="#f5f5f5">{t["c2"]}</option><option value="#000000">{t["c3"]}</option></select></div>\n'
     f'<div><label for="base">{t["base"]}</label><input id="base" type="text" maxlength="60" placeholder="{t["ph"]}"></div>\n</div>\n'
     f'<p><button id="run" class="btn" disabled>{t["run"]}</button> <button id="zip" class="btn secondary" disabled>{t["zip"]}</button></p>\n<p id="status" class="note" aria-live="polite"></p>\n<p id="warns" class="note warn"></p>\n<div id="res"></div>\n</div>\n'
     f'<p class="note">{t["free"]}</p>\n<p><img src="/sample-sets.webp" width="1600" height="640" alt="{t["alt"]}" style="width:100%;height:auto;border-radius:10px"></p>\n<p class="note">{t["cap"]}</p>\n'
     f'<h2>{t["sizesh"]}</h2>\n<div class="tablewrap"><table><tr>'+"".join(f"<th>{x}</th>" for x in t["th"])+"</tr>\n"+"\n".join(f"<tr><td>{n}</td><td>{s}</td><td>{w}</td></tr>" for _,n,s,w in rows)+"</table></div>\n"
     f'<h2 id="pro">Pro</h2>\n<div class="card"><div class="price" id="price">$19 <span class="note" style="font-weight:400">{t["once"]}</span></div>\n<ul>'+"".join(f"<li>{x}</li>" for x in t["pros"])+
     f'</ul>\n<p><a class="btn" id="buy" href="https://www.creem.io/product/prod_6rYt5t8qH9je714pVt8z6k">{t["buy"]} – $19</a></p>\n<p>{t["refund"].format(m=mail)}</p>\n<p class="note">{t["pay"]}</p></div>\n'
     f'<h2 id="activate">{t["act"]}</h2>\n<div class="card"><label for="key">{t["keyl"]}</label><input id="key" type="text" autocomplete="off" placeholder="XXXXX-XXXXX-XXXXX-XXXXX">\n<p><button id="go" class="btn">{t["go"]}</button></p><p id="msg" class="note" aria-live="polite"></p></div>\n'
     f'<h2>{t["faq"]}</h2>\n'+"\n".join(f"<p><strong>{a}</strong> {b}</p>" for a,b in t["q"])+
     f'\n<p class="note">{t["src"]} '+", ".join(f'<a href="/{s}">{n}</a>' for s,n,_,_ in rows)+f'. {t["heic"]} <a href="/vendor/LICENSES.txt">{t["lic"]}</a>.</p>\n'+act+"\n"+js)
for _l in _T: guides[_l]=(_T[_l]["title"],_T[_l]["desc"],"legal",loc_page(_l))
_t,_d,_c,_b=guides["de"]; guides["de"]=(_t,_d,_c,_b.replace('<h2 id="pro">','<p class="note"><strong>Neu bei Etsy:</strong> Die meisten Angebote brauchen ein unbearbeitetes Foto des echten Artikels. Zuschneiden, verkleinern und Wasserzeichen sind ohne KI erlaubt. <a href="/etsy-unbearbeitetes-foto">Regel lesen und Fotos prüfen</a>.</p>\n<h2 id="pro">',1))
# ---- Browser extension page. Add Firefox here once addons.mozilla.org lists it.
guides["browser-extension"]=("Browser Extension for Marketplace Sellers", "Free Microsoft Edge extension: check title length and Etsy tags, estimate Etsy fees and resize listing photos without leaving your browser.", "legal", """
<h1>Check titles, tags and photos without leaving your listing</h1>
<p class="lead">The free ShopPhoto Kit extension puts the checks you repeat for every listing behind one toolbar button.</p>
<p><a class="btn" href="https://microsoftedge.microsoft.com/addons/detail/alhlgoeeoegccnekpdaecdpcfdpbogac">Get it for Microsoft Edge</a></p>
<p class="note">Works in Microsoft Edge on a computer. A Firefox version is waiting for Mozilla's review.</p>
<p><img src="/extension.webp" width="1280" height="800" alt="The extension popup showing title length for Amazon, eBay and Etsy, an Etsy tag check and a fee estimate" style="width:100%;height:auto;border-radius:10px"></p>
<h2>What it does</h2>
<ul>
<li><strong>Title length:</strong> characters left for Amazon (75 in most categories), eBay (80) and Etsy (140) as you type. It also finds hidden characters that use up space.</li>
<li><strong>Etsy tags:</strong> counts them, flags any over 20 characters and points out repeats.</li>
<li><strong>Etsy fees:</strong> enter price, shipping and costs to see what a US shop keeps.</li>
<li><strong>Photos:</strong> up to 10 at a time, sized for Etsy, Amazon, Shopify, eBay and Instagram.</li>
</ul>
<h2>What it asks for</h2>
<p>Nothing. It requests no permissions, needs no account and sends no data. Photos stay on your device. The title, tags and prices you type are saved only in your browser so they're there next time. See the <a href="/privacy">privacy policy</a>.</p>
<h2>When to use the website instead</h2>
<p>The extension doesn't open iPhone HEIC photos and has no ZIP download. For those, or for more than 10 photos at once, use the <a href="/multi-marketplace-photos">all-marketplaces tool</a>. HEIC works there for free; larger batches and the ZIP are part of <a href="/pricing">Pro</a>.</p>
<p class="note">The interface is available in English, German, French, Spanish and Chinese. ShopPhoto Kit is independent and not affiliated with Etsy, Amazon, Shopify, eBay or Microsoft.</p>
""")
# ---- Whole-catalog Amazon title check. Reads the All Listings report (.txt), the Category Listings report (.xlsx/.xlsm) or any CSV with a title column.
BULK = r"""
<h1>Check every Amazon title in your catalog at once</h1>
<p class="lead">Drop in a listing report from Seller Central and get a list of every title over 75 characters, with banned characters, repeated words and hidden characters. The file is read in your browser and never uploaded.</p>
<div class="card">
<div id="drop" class="drop" tabindex="0" role="button">Drop your report here or click to choose (.txt, .csv, .xlsx, .xlsm)</div>
<input id="file" type="file" accept=".txt,.tsv,.csv,.xlsx,.xlsm" hidden>
<p><button id="demo" class="btn secondary" type="button">Try it with sample data</button> <button id="csv" class="btn" type="button" hidden>Download the full list (CSV)</button></p>
<p id="status" class="note" aria-live="polite"></p>
<div id="tiles" class="tiles"></div>
<div id="bar" hidden><label for="show">Show</label><select id="show" style="max-width:320px"></select></div>
<div class="tablewrap"><table id="res"></table></div>
<p id="more" class="note"></p>
</div>
<h2>Where to get the file</h2>
<ul>
<li><strong>All Listings report</strong> (quickest): in Seller Central, open Inventory Reports, request the All Listings report and download the .txt file.</li>
<li><strong>Category Listings report</strong>: a spreadsheet with your full product data. Amazon says you can edit Item name and Item highlights in it and upload it again to update listings in bulk.</li>
<li><strong>Any other list</strong>: a CSV or Excel file with a column named Title, Item name or Product name.</li>
</ul>
<h2>What it checks</h2>
<div class="tablewrap"><table>
<tr><th>Check</th><th>Why it matters</th></tr>
<tr><td>Over 75 characters</td><td>The limit for non-media categories since July 27, 2026, spaces included. Amazon recommends shorter titles for listings that go over, and brand owners get 14 days to review AI-generated changes.</td></tr>
<tr><td>Characters Amazon doesn't allow</td><td>Such as ! $ ? _ { } ^ and similar symbols, plus emoji.</td></tr>
<tr><td>A word used more than twice</td><td>Amazon's title rules limit repetition, apart from small words such as "and" or "for".</td></tr>
<tr><td>Hidden characters</td><td>Left over from copy and paste. You can't see them, but they use up the limit.</td></tr>
<tr><td>Same title on several SKUs</td><td>Fine for some variations, worth a look for everything else.</td></tr>
</table></div>
<h2>About the suggested split</h2>
<p>For titles that are too long, the list adds a first draft: the start of your title cut at a natural break, and the rest moved to Item highlights, which holds up to 125 characters. It only moves your own words and doesn't know which detail sells the product, so read each one before you upload it. For how to choose, see <a href="/amazon-title-75-characters">rewriting titles for the 75-character limit</a>.</p>
<div class="card" id="pilot"><h2 style="margin-top:0">Hundreds of listings to rewrite?</h2>
<p>We're building a tool that rewrites a whole catalog from the same report: Amazon titles and highlights, plus versions for eBay, Etsy and Shopify in several languages, for you to review before anything goes live. It isn't for sale yet. We're looking for a few sellers and agencies to test it on real reports, free. <a href="/catalog-rewrite">See what you get</a>.</p>
<p><a class="btn" href="mailto:13553051405@163.com?subject=Catalog%20rewrite%20test&body=Marketplaces%20I%20sell%20on%3A%0AAbout%20how%20many%20SKUs%3A%0ALanguages%20I%20need%3A">Ask to join the test</a></p>
<p class="note">Please don't attach your report to the first email. We'll reply in English or Chinese.</p></div>
<p class="note">Rules last checked December 2026. Media products such as books, music and video follow different title rules, so ignore the length result for those. ShopPhoto Kit isn't affiliated with Amazon. Spreadsheets are opened with fflate (MIT); see <a href="/vendor/LICENSES.txt">licenses</a>.</p>
<style>.tiles{display:grid;grid-template-columns:repeat(auto-fit,minmax(130px,1fr));gap:10px;margin:6px 0 14px}.tiles div{border:1px solid var(--line);border-radius:10px;padding:10px 12px;font-size:13px;color:var(--muted);line-height:1.35}.tiles b{display:block;font-size:24px;color:var(--fg);font-variant-numeric:tabular-nums}#res td{vertical-align:top;font-size:14px}#res td:nth-child(2){min-width:240px}#res .s{color:var(--muted)}</style>
<script src="/vendor/fflate-0.8.4.js"></script>
<script>
(function(){
function $(i){return document.getElementById(i)}
var HID=/[\u00AD\u034F\u061C\u180E\u200B-\u200F\u2028-\u202E\u2060-\u2064\uFEFF]/g,BAD=/[!$?_{}^\u00AC\u00A6]/g,EMO=/\p{Extended_Pictographic}/u;
var STOP=new Set('a an and the for of with in to on by or at from as is \u0026 de la le les el los las y et un une und der die das mit f\u00fcr von para con pour avec di e il per'.split(' '));
var rows=[],SHOW=50;
function len(t){return Array.from(t).length}
function clean(t){return t.replace(HID,'').replace(/\s+/g,' ').trim()}
function split(t){
 t=clean(t);if(len(t)<=75)return null;
 var a=Array.from(t),cut=-1,i;
 for(i=75;i>=40;i--){var c=a[i],n=a[i+1];if(/[,|;(]/.test(c)||(/[-\u2013\u2014]/.test(c)&&n===' '&&a[i-1]===' ')){cut=i;break}}
 if(cut<0)for(i=75;i>=25;i--)if(a[i]===' '){cut=i;break}
 if(cut<0)cut=75;
 var h=a.slice(0,cut).join('').replace(/[\s,|;(\-\u2013\u2014]+$/,''),r=a.slice(cut).join('').replace(/^[\s,|;\-\u2013\u2014]+/,'');
 if(r[0]==='('&&r.indexOf(')')<0)r=r.slice(1);
 var ra=Array.from(r),lost=false;if(ra.length>125){lost=true;var k=125;while(k>60&&ra[k]!==' ')k--;r=ra.slice(0,k).join('').replace(/[\s,|;(\-]+$/,'')}
 return {name:h,hi:r,lost:lost}}
function check(t){
 var o={n:len(t.trim()),bad:[],rep:[],hid:(t.match(HID)||[]).length};
 o.bad=Array.from(new Set(t.match(BAD)||[]));if(EMO.test(t.replace(/[\u00A9\u00AE\u2122]/g,'')))o.bad.push('emoji');
 var c={};clean(t).toLowerCase().split(/[^\p{L}\p{N}']+/u).forEach(function(w){if(w.length>1&&!STOP.has(w))c[w]=(c[w]||0)+1});
 o.rep=Object.keys(c).filter(function(w){return c[w]>2});o.long=o.n>75;return o}
var TITLE=/^(item[ _-]?name(#1\.value)?|item_name\[.*\]#1\.value|title|product[ _-]?(name|title)|listing title|titel|titre|t\u00edtulo|\u5546\u54c1\u540d\u79f0|\u6807\u9898)$/i,SKU=/^(seller[ _-]?sku|contribution_sku(#1\.value)?|item_sku|sku|variant sku)$/i,ASIN=/^(asin1?|merchant_suggested_asin(#1\.value)?)$/i;
function norm(v){return String(v==null?'':v).replace(/^\uFEFF/,'').trim()}
function locate(g){
 var best=null;for(var r=0;r<Math.min(g.length,12);r++){var row=g[r]||[],t=-1,s=-1,a=-1;
  for(var i=0;i<row.length;i++){var v=norm(row[i]);if(!v)continue;if(t<0&&(TITLE.test(v)||/^item_name(\[[^\]]*\])?#1\.value$/i.test(v)))t=i;if(s<0&&(SKU.test(v)||/^contribution_sku/i.test(v)))s=i;if(a<0&&ASIN.test(v))a=i}
  if(t>=0)best={r:r,t:t,s:s<0&&best?best.s:s,a:a<0&&best?best.a:a}}
 return best}
function take(g){
 var h=locate(g);if(!h)return null;var out=[];
 for(var r=h.r+1;r<g.length;r++){var row=g[r]||[],t=String(row[h.t]==null?'':row[h.t]);if(!clean(t))continue;var s=h.s<0?'':norm(row[h.s]);if(/^abc123$/i.test(s)&&r===h.r+1)continue;out.push({t:t,sku:s,asin:h.a<0?'':norm(row[h.a])})}
 return out}
function delim(s,d){
 if(d==='\t'){return s.split(/\r\n|\n|\r/).map(function(l){return l.split('\t')})}
 var g=[],row=[],c='',q=false;for(var i=0;i<s.length;i++){var x=s[i];
  if(q){if(x==='"'){if(s[i+1]==='"'){c+='"';i++}else q=false}else c+=x}
  else if(x==='"'&&c==='')q=true;else if(x===d){row.push(c);c=''}else if(x==='\n'||x==='\r'){if(x==='\r'&&s[i+1]==='\n')i++;row.push(c);c='';g.push(row);row=[]}else c+=x}
 if(c||row.length){row.push(c);g.push(row)}return g}
function text(u8){
 if(u8[0]===255&&u8[1]===254)return new TextDecoder('utf-16le').decode(u8);
 try{return new TextDecoder('utf-8',{fatal:true}).decode(u8)}catch(e){return new TextDecoder('windows-1252').decode(u8)}}
function un(s){return s.replace(/&(#x[0-9a-f]+|#\d+|amp|lt|gt|quot|apos);/gi,function(m,e){e=e.toLowerCase();return e[0]==='#'?String.fromCodePoint(e[1]==='x'?parseInt(e.slice(2),16):+e.slice(1)):{amp:'&',lt:'<',gt:'>',quot:'"',apos:"'"}[e]}).replace(/_x([0-9A-F]{4})_/g,function(m,h){return String.fromCharCode(parseInt(h,16))})}
function runs(x){var o='',m,re=/<(?:\w+:)?t(?:\s[^>]*)?>([\s\S]*?)<\/(?:\w+:)?t>/g;x=x.replace(/<(?:\w+:)?rPh[\s\S]*?<\/(?:\w+:)?rPh>/g,'');while(m=re.exec(x))o+=m[1];return un(o)}
function col(r){var n=0;for(var i=0;i<r.length;i++){var c=r.charCodeAt(i);if(c<65||c>90)break;n=n*26+c-64}return n-1}
function xlsx(u8){
 var z=fflate.unzipSync(u8,{filter:function(f){return /^xl\/(sharedStrings\.xml|worksheets\/sheet\d+\.xml)$/i.test(f.name)}}),dec=new TextDecoder(),ss=[],m,re;
 var sk=Object.keys(z).filter(function(n){return /sharedStrings/i.test(n)})[0];
 if(sk){re=/<(?:\w+:)?si(?:\s[^>]*)?(?:\/>|>([\s\S]*?)<\/(?:\w+:)?si>)/g;var s=dec.decode(z[sk]);while(m=re.exec(s))ss.push(runs(m[1]||''))}
 var best=null;Object.keys(z).filter(function(n){return /worksheets/i.test(n)}).forEach(function(n){
  var x=dec.decode(z[n]),g=[],rr=/<(?:\w+:)?row(\s[^>]*)?>([\s\S]*?)<\/(?:\w+:)?row>/g,q;
  while(q=rr.exec(x)){var num=/\br="(\d+)"/.exec(q[1]||''),row=[],cc=/<(?:\w+:)?c(\s[^>]*?)?(?:\/>|>([\s\S]*?)<\/(?:\w+:)?c>)/g,k,next=0;
   while(k=cc.exec(q[2])){var at=k[1]||'',ref=/\br="([A-Z]+)/.exec(at),ty=/\bt="(\w+)"/.exec(at),i=ref?col(ref[1]):next;next=i+1;if(!k[2])continue;
    if(ty&&ty[1]==='inlineStr')row[i]=runs(k[2]);else{var v=/<(?:\w+:)?v(?:\s[^>]*)?>([\s\S]*?)<\/(?:\w+:)?v>/.exec(k[2]);if(v)row[i]=ty&&ty[1]==='s'?ss[+v[1]]:un(v[1])}}
   g[num?num[1]-1:g.length]=row}
  var o=take(g);if(o&&(!best||o.length>best.length))best=o});
 return best}
function esc(s){return s.replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
var KIND={any:'Every title with an issue',long:'Over 75 characters',bad:'Banned characters',rep:'Repeated words',hid:'Hidden characters',dup:'Same title on several SKUs'};
function has(r,k){return k==='any'?(r.long||r.bad.length||r.rep.length||r.hid||r.dup>1):k==='bad'||k==='rep'?r[k].length>0:k==='dup'?r.dup>1:!!r[k]}
function notes(r){var o=[];if(r.long)o.push((r.n-75)+' over');if(r.bad.length)o.push('not allowed: '+r.bad.join(' '));if(r.rep.length)o.push('repeated: '+r.rep.slice(0,4).join(', '));if(r.hid)o.push(r.hid+' hidden');if(r.dup>1)o.push('on '+r.dup+' SKUs');return o}
function analyse(list,name){
 var c=new Map();rows=list.map(function(x){var r=Object.assign(x,check(x.t));r.fix=r.long?split(x.t):null;var k=clean(x.t).toLowerCase();c.set(k,(c.get(k)||0)+1);r.key=k;return r});rows.forEach(function(r){r.dup=c.get(r.key)});
 var cnt=function(k){return rows.filter(function(r){return has(r,k)}).length},nf=new Intl.NumberFormat('en-US');
 $('tiles').innerHTML='<div><b>'+nf.format(rows.length)+'</b>titles checked</div>'+['long','bad','rep','hid','dup'].map(function(k){return '<div><b>'+nf.format(cnt(k))+'</b>'+KIND[k].toLowerCase()+'</div>'}).join('');
 $('show').innerHTML=Object.keys(KIND).map(function(k){return '<option value="'+k+'">'+KIND[k]+' ('+nf.format(cnt(k))+')</option>'}).join('');
 $('bar').hidden=false;$('csv').hidden=false;$('status').textContent=name+': '+nf.format(cnt('any'))+' of '+nf.format(rows.length)+' titles need a look.';table()}
function table(){
 var k=$('show').value,l=rows.filter(function(r){return has(r,k)});if(!l.length){$('res').innerHTML='';$('more').textContent='Nothing here. These titles pass this check.';return}
 $('res').innerHTML='<tr><th>SKU</th><th>Title</th><th>Length</th><th>Notes</th></tr>'+l.slice(0,SHOW).map(function(r){return '<tr><td>'+esc(r.sku||r.asin||'\u2013')+'</td><td>'+esc(clean(r.t))+(r.fix?'<br><span class="s">Draft name: '+esc(r.fix.name)+'<br>Draft highlights: '+esc(r.fix.hi)+'</span>':'')+'</td><td>'+r.n+'</td><td>'+esc(notes(r).join('; '))+'</td></tr>'}).join('');
 $('more').textContent=l.length>SHOW?'Showing the first '+SHOW+' of '+l.length.toLocaleString('en-US')+'. The CSV has them all.':''}
$('show').onchange=table;
$('csv').onclick=function(){
 var q=function(v){v=String(v);if(/^[=+\-@\t\r]/.test(v))v="'"+v;return '"'+v.replace(/"/g,'""')+'"'},o=[['SKU','ASIN','Current title','Length','Over 75 by','Issues','Draft item name','Draft length','Draft item highlights','Highlights length','Words left out'].map(q).join(',')];
 rows.forEach(function(r){var f=r.fix;o.push([r.sku,r.asin,r.t,r.n,r.long?r.n-75:0,notes(r).join('; '),f?f.name:'',f?len(f.name):'',f?f.hi:'',f?len(f.hi):'',f&&f.lost?'yes':''].map(q).join(','))});
 var a=document.createElement('a'),u=URL.createObjectURL(new Blob(['\ufeff'+o.join('\r\n')],{type:'text/csv'}));a.href=u;a.download='amazon-title-check.csv';a.click();setTimeout(function(){URL.revokeObjectURL(u)},5000)};
function fail(m){rows=[];$('tiles').innerHTML='';$('res').innerHTML='';$('more').textContent='';$('bar').hidden=true;$('csv').hidden=true;$('status').textContent=m}
async function load(f){
 if(!f)return;fail('Reading '+f.name+'\u2026');await new Promise(function(r){setTimeout(r,30)});
 try{var u8=new Uint8Array(await f.arrayBuffer()),l;
  if(u8[0]===0x50&&u8[1]===0x4B)l=xlsx(u8);
  else if(u8[0]===0xD0&&u8[1]===0xCF)return fail('This is an old .xls file or a password-protected workbook. Save it as .xlsx and try again.');
  else{var s=text(u8),head=s.slice(0,4000).split(/\r\n|\n|\r/)[0],d=head.indexOf('\t')>=0?'\t':(head.split(';').length>head.split(',').length?';':',');l=take(delim(s,d))}
  if(!l)return fail('No title column found in '+f.name+'. The file needs a column named item-name, Item Name or Title.');
  if(!l.length)return fail('The title column in '+f.name+' is empty.');
  analyse(l,f.name)}catch(e){console.error(e);fail('Could not read '+f.name+'. Try the .txt report, or save the sheet as .xlsx or .csv.')}}
var drop=$('drop'),inp=$('file');drop.onclick=function(){inp.click()};drop.onkeydown=function(e){if(e.key==='Enter'||e.key===' '){e.preventDefault();inp.click()}};
drop.ondragover=function(e){e.preventDefault();drop.classList.add('over')};drop.ondragleave=function(){drop.classList.remove('over')};drop.ondrop=function(e){e.preventDefault();drop.classList.remove('over');load(e.dataTransfer.files[0])};inp.onchange=function(){load(inp.files[0]);inp.value=''};
$('demo').onclick=function(){analyse([
 ['MUG-BLU-12','Oakfield Handmade Ceramic Coffee Mug 12 oz, Speckled Blue Stoneware Mug for Tea and Coffee, Microwave and Dishwasher Safe, Gift for Mom'],
 ['MUG-GRN-12','Oakfield Handmade Ceramic Coffee Mug, 12 oz, Speckled Green'],
 ['TWL-SET-6','Bath Towel Set Bath Towels Cotton Bath Towel 6 Pack - Soft Absorbent Quick Dry Towels for Bathroom, Gym and Spa'],
 ['LMP-DSK-01','LED Desk Lamp!! Best Price $$ Dimmable, USB Charging Port'],
 ['BAG-CNV-01','Canvas\u200b Tote\u200b Bag with Zipper and Inner Pocket, Natural'],
 ['BAG-CNV-02','Canvas\u200b Tote\u200b Bag with Zipper and Inner Pocket, Natural']].map(function(x){return{sku:x[0],asin:'',t:x[1]}}),'Sample data')};
})();
</script>
"""
guides["amazon-title-bulk-checker"]=("Amazon Title Bulk Checker: Find Every Title Over 75 Characters", "Free: open your Seller Central listing report and see every Amazon title over 75 characters, banned characters and repeated words. Nothing is uploaded.", "legal", BULK)
# ---- Catalog rewrite pilot: the higher-priced product, not for sale yet. Sign-up composes an email; nothing is sent from the page.
CATALOG = r"""
<h1>Rewrite your whole catalog for Amazon's 75-character titles, and every other marketplace</h1>
<p class="lead">Send one listing report. Get back a spreadsheet with a new Amazon title and Item Highlights for every product, plus matching titles for eBay, Etsy and Shopify and in German, French and Spanish, ready for you to review.</p>
<div class="card"><strong>Status: free pilot.</strong> This isn't for sale yet and there is nothing to pay. We're looking for a small number of sellers and agencies with real catalogs to try it and tell us what's wrong with it. <a href="#join">Ask to join</a> or <a href="#sample">see a 10-product sample</a>.</div>
<div class="card"><strong>Agency that can't share client data?</strong> You don't have to. Send a plain list of 10 to 20 titles with no client name, SKU or account details, change the brand to a placeholder, or use products of your own. That's enough to judge the drafts. If your contract rules out any outside service, please don't send client data at all.</div>
<h2>Who it's for</h2>
<ul>
<li><strong>Amazon sellers with hundreds or thousands of SKUs</strong> whose titles went over the 75-character limit on July 27, 2026, and who don't want to rewrite them one by one.</li>
<li><strong>Sellers on several marketplaces</strong> who keep separate titles for Amazon (75), eBay (80), Etsy (140) and Shopify, and want them to stay consistent.</li>
<li><strong>Agencies and listing managers</strong> who do this work for several brands and want a first draft they can check instead of a blank page.</li>
</ul>
<h2>What you get back</h2>
<div class="tablewrap"><table>
<tr><th>Column</th><th>Rule it follows</th></tr>
<tr><td>Amazon title</td><td>75 characters or fewer, brand and product type first, no characters Amazon rejects, no word more than twice</td></tr>
<tr><td>Item Highlights</td><td>Up to 125 characters, the details that no longer fit in the title, as short phrases</td></tr>
<tr><td>eBay title</td><td>Up to 80 characters, written to use the space, in eBay's suggested order</td></tr>
<tr><td>Etsy title</td><td>Up to 140 characters but short, following Etsy's advice of fewer than 15 words with the item first</td></tr>
<tr><td>Shopify title</td><td>A clean product name for your own store</td></tr>
<tr><td>German, French, Spanish</td><td>Amazon title and highlights in each language you ask for</td></tr>
<tr><td>Flags</td><td>Rows we're unsure about, such as missing brand or a claim that needs checking, so you know where to look first</td></tr>
</table></div>
<p>Every row keeps your SKU and ASIN, so the file can go back into your own upload process. Nothing changes on any marketplace until you upload it yourself: we never ask for your Seller Central login.</p>
<h2>One row, as an example</h2>
<p class="note">Made-up product and brand. The numbers are character counts, spaces included.</p>
<div class="tablewrap"><table>
<tr><th>Field</th><th>Text</th><th>Chars</th></tr>
<tr><td>Before</td><td><em>Personalized Leather Dog Collar with Engraved Brass Name Plate, Handmade Gift for Dog Lovers, Brown</em></td><td>99</td></tr>
<tr><td>Amazon title</td><td><code>Oakpaw Personalized Leather Dog Collar, Brown, Medium</code></td><td>53</td></tr>
<tr><td>Item Highlights</td><td><code>Engraved brass name plate, full-grain leather, handmade, gift for dog lovers</code></td><td>76</td></tr>
<tr><td>eBay title</td><td><code>Oakpaw Personalized Leather Dog Collar Engraved Brass Name Plate Brown Medium</code></td><td>77</td></tr>
<tr><td>Etsy title</td><td><code>Personalized Leather Dog Collar with Engraved Brass Name Plate, Brown, Medium</code></td><td>77</td></tr>
<tr><td>Shopify title</td><td><code>Personalized Leather Dog Collar, Engraved Name Plate</code></td><td>52</td></tr>
<tr><td>Amazon.de</td><td><code>Oakpaw Personalisiertes Lederhalsband für Hunde, Braun, Größe M</code></td><td>63</td></tr>
<tr><td>Amazon.fr</td><td><code>Oakpaw Collier pour chien en cuir personnalisé, marron, taille M</code></td><td>64</td></tr>
<tr><td>Amazon.es</td><td><code>Oakpaw Collar de cuero personalizado para perro, marrón, talla M</code></td><td>64</td></tr>
</table></div>
{SAMPLE10}
<p class="note">Other Amazon stores can set their own title rules. During the pilot we keep every Amazon title within 75 characters unless you tell us otherwise.</p>
<h2>Why not just accept Amazon's suggestions?</h2>
<p>You can, and for a small shop that may be enough. Amazon's suggestions only change your Amazon listings, one at a time, and you still have to check that nothing important was dropped. This is for when you'd rather review a whole catalog in one spreadsheet and keep your other marketplaces and languages in step.</p>
<h2>How the pilot works</h2>
<ol>
<li>Fill in the short form below. It writes an email for you; nothing is sent from this page.</li>
<li>We reply within two business days, in English or Chinese, and tell you which report to export.</li>
<li>You send the report, or just the rows you want to try. A list of titles is enough. Pilot catalogs are done free, up to 100 products.</li>
<li>You get the spreadsheet back, check it, and tell us what you'd change. That feedback is the price of the pilot.</li>
</ol>
<p>Drafts are written with AI and then checked by rules for length, banned characters and repeated words. They're a first draft for you to review, not something to upload unread.</p>
<h2>What it will cost after the pilot</h2>
<p>Not decided yet. Our working idea is about $1 per product with a minimum of $99 per catalog, and a monthly plan for agencies. We'll tell you the price before you're ever asked to pay, and you can stop at any time.</p>
<div class="card" id="join"><h2 style="margin-top:0">Ask to join the pilot</h2>
<label for="cr-who">I am</label>
<select id="cr-who"><option>A seller</option><option>An agency or listing manager</option><option>A brand with its own team</option></select>
<label for="cr-n">About how many products</label>
<select id="cr-n"><option>Under 100</option><option selected>100 to 500</option><option>500 to 2,000</option><option>Over 2,000</option></select>
<fieldset class="cr-box"><legend>Marketplaces</legend>
<label><input type="checkbox" name="cr-m" value="Amazon US" checked> Amazon US</label>
<label><input type="checkbox" name="cr-m" value="Amazon Europe"> Amazon Europe</label>
<label><input type="checkbox" name="cr-m" value="eBay"> eBay</label>
<label><input type="checkbox" name="cr-m" value="Etsy"> Etsy</label>
<label><input type="checkbox" name="cr-m" value="Shopify"> Shopify</label>
<label><input type="checkbox" name="cr-m" value="Walmart"> Walmart</label></fieldset>
<fieldset class="cr-box"><legend>Languages besides English</legend>
<label><input type="checkbox" name="cr-l" value="German"> German</label>
<label><input type="checkbox" name="cr-l" value="French"> French</label>
<label><input type="checkbox" name="cr-l" value="Spanish"> Spanish</label>
<label><input type="checkbox" name="cr-l" value="Italian"> Italian</label>
<label><input type="checkbox" name="cr-l" value="Chinese"> Chinese</label></fieldset>
<label for="cr-note">Anything else (optional)</label>
<textarea id="cr-note" rows="3" placeholder="For example: what you sell, or what went wrong when you tried other tools"></textarea>
<p><button id="cr-go" class="btn" type="button">Write the email</button></p>
<div id="cr-out" hidden><p class="note">If no email window opened, send this to <strong>{EMAIL}</strong> with the subject <strong>Catalog rewrite test</strong>:</p>
<textarea id="cr-text" rows="8" readonly></textarea>
<p><button id="cr-copy" class="btn" type="button">Copy the text</button> <span id="cr-msg" class="note"></span></p></div>
<p class="note">Please don't attach your report to the first email. We use what you send only to make and discuss your rewrite and delete it within 30 days of the pilot ending. See the <a href="/privacy">privacy policy</a>.</p></div>
<p>Want to see how many titles are over the limit first? The <a href="/amazon-title-bulk-checker">free bulk title checker</a> reads the same report in your browser. For single titles, use the <a href="/listing-title-checker">title length checker</a>, or read <a href="/amazon-title-75-characters">how to rewrite for 75 characters</a>.</p>
<p class="note">ShopPhoto Kit is independent and not affiliated with Amazon, eBay, Etsy, Shopify or Walmart.</p>
<style>.cr-box{border:1px solid var(--line);border-radius:10px;margin:12px 0;padding:8px 12px}.cr-box label{display:inline-block;margin:4px 14px 4px 0;font-weight:normal}.cr-box input{width:auto;margin-right:4px}#join select,#join textarea{width:100%;box-sizing:border-box;font:inherit;padding:8px;margin:4px 0 10px}</style>
<script>
(function(){
var $=function(i){return document.getElementById(i)},to='{EMAIL}',sub='Catalog rewrite test';
function vals(n){return Array.prototype.filter.call(document.getElementsByName(n),function(x){return x.checked}).map(function(x){return x.value}).join(', ')||'none'}
$('cr-go').addEventListener('click',function(){
 var b='I am: '+$('cr-who').value+'\nAbout how many products: '+$('cr-n').value+'\nMarketplaces: '+vals('cr-m')+'\nLanguages besides English: '+vals('cr-l');
 var n=$('cr-note').value.trim();if(n)b+='\nNotes: '+n;
 $('cr-text').value=b;$('cr-out').hidden=false;
 location.href='mailto:'+to+'?subject='+encodeURIComponent(sub)+'&body='+encodeURIComponent(b);
});
$('cr-copy').addEventListener('click',function(){
 var t=$('cr-text');t.select();
 var done=function(){$('cr-msg').textContent='Copied.'};
 if(navigator.clipboard)navigator.clipboard.writeText(t.value).then(done,function(){document.execCommand('copy');done()});else{document.execCommand('copy');done()}
});
})();
</script>
""".replace("{EMAIL}", EMAIL)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import catalog_sample as _cs, html as _html
_cs.check()
def _sample10():
    e=_html.escape
    over=sum(len(r["before"])>75 for r in _cs.S)
    lab=dict(_cs.COLS)
    out=[f'<h2 id="sample">A 10-product sample, every column</h2><p>Ten made-up products from nine brands, plus one with no brand, the kind of mix an agency gets. {("All 10" if over==10 else str(over)+" of the 10")} original titles are over 75 characters. Every row below was drafted the way pilot catalogs are and then checked by script: Amazon titles in all four languages at 75 characters or fewer, highlights at 125 or fewer, eBay at 80, no characters Amazon rejects, no word used more than twice, brand first where there is one. <a href="/catalog-rewrite-sample.csv" download>Download the sample as a spreadsheet (CSV)</a>.</p>',
         '<p class="note">German, French and Spanish usually run longer than English, so they are rewritten to fit, not translated word for word: a detail that doesn\'t fit moves to the highlights. The yellow notes are the part that saves the most time: they show what a reviewer has to check before upload.</p>']
    for r in _cs.S:
        rows="".join(f'<tr><td>{e(lab[k])}</td><td>{e(r[k]) if r[k] else "<em>left empty</em>"}</td><td>{len(r[k]) if r[k] else ""}</td></tr>' for k,_ in _cs.COLS[1:-1])
        name=r["brand"] or "No brand"
        out.append(f'<details class="cs"><summary><strong>{e(name)}</strong>: {e(r["amazon"])} <span class="note">({len(r["before"])} → {len(r["amazon"])} chars)</span></summary><div class="tablewrap"><table><tr><th>Field</th><th>Text</th><th>Chars</th></tr>{rows}</table></div><p class="csflag"><strong>Check before upload:</strong> {e(r["flags"])}</p></details>')
    out.append('<style>details.cs{border:1px solid var(--line);border-radius:10px;margin:8px 0;padding:8px 12px}details.cs summary{cursor:pointer}.csflag{background:#fff8db;border-radius:8px;padding:8px 10px}</style>')
    return "\n".join(out)
CATALOG = CATALOG.replace("{SAMPLE10}", _sample10())
open(os.path.join(root, "catalog-rewrite-sample.csv"), "w", encoding="utf-8", newline="").write(_cs.csv_text())
guides["catalog-rewrite"]=("Amazon Catalog Title Rewrite for 75 Characters, plus eBay, Etsy and Shopify (Free Pilot)", "Rewrite every Amazon title in your catalog to 75 characters with Item Highlights, plus eBay, Etsy and Shopify titles and German, French and Spanish versions. Free pilot for sellers and agencies.", "legal", CATALOG)
import zh_catalog
guides["zh-catalog"]=("整店标题改写：亚马逊 75 字符、多平台、多语言（免费试用）", "把整店亚马逊标题改到 75 字符以内，附 125 字符商品亮点，还可加 eBay、Etsy、Shopify 标题和德、法、西站标题。最多 100 个商品免费试用。", "legal", zh_catalog.page(EMAIL))
pages.update(guides)
for slug,(title,desc,cls,body) in pages.items():
    with open(os.path.join(root, slug + ".html"), "w") as f:
        h, t = HEAD.format(title=title, desc=desc, cls=cls, slug=slug), FOOT
        alt = "".join(f'<link rel="alternate" hreflang="{c}" href="https://shopphotokit.net/{u}">' for c,u in [("en","multi-marketplace-photos"),("zh","zh"),("de","de"),("fr","fr"),("es","es"),("x-default","multi-marketplace-photos")])
        if slug in LOCALES or slug == "multi-marketplace-photos": h = h.replace("</head>", alt + "</head>")
        if slug in ("etsy-unedited-photo", "etsy-unbearbeitetes-foto"):
            h = h.replace("</head>", "".join(f'<link rel="alternate" hreflang="{c}" href="https://shopphotokit.net/{u}">' for c,u in [("en","etsy-unedited-photo"),("de","etsy-unbearbeitetes-foto"),("x-default","etsy-unedited-photo")]) + "</head>")
        if slug == "etsy-unbearbeitetes-foto":
            n, o = _T["de"]["nav"], _T["de"]["foot"]
            h = h.replace('lang="en"', 'lang="de"', 1)
            h = re.sub(r"<nav>.*?</nav>", f'<nav><a href="/de#pro">{n[0]}</a><a href="/de#activate">{n[1]}</a><a href="/etsy-unedited-photo">English</a></nav>', h)
            t = f'</main><footer class="site"><div><a href="/terms">{o[0]}</a><a href="/privacy">{o[1]}</a><a href="/refund">{o[2]}</a><a href="/">{o[3]}</a><a href="mailto:{EMAIL}">{o[4]}</a></div><div>© 2026 ShopPhoto Kit</div></footer></body></html>'
        if slug in ("catalog-rewrite", "zh-catalog"):
            h = h.replace("</head>", "".join(f'<link rel="alternate" hreflang="{c}" href="https://shopphotokit.net/{u}">' for c,u in [("en","catalog-rewrite"),("zh","zh-catalog"),("x-default","catalog-rewrite")]) + "</head>")
        if slug == "zh-catalog":
            h = h.replace('lang="en"', 'lang="zh-CN"', 1)
            h = re.sub(r'<script src="/offer\.js[^>]*></script>', "", h)  # the photo-tool offer doesn't belong on this page
            h = re.sub(r"<nav>.*?</nav>", '<nav><a href="#sample">样例</a><a href="/zh">图片工具</a><a href="/catalog-rewrite">English</a></nav>', h)
            t = f'</main><footer class="site"><div><a href="/terms">服务条款</a><a href="/privacy">隐私政策</a><a href="/">全部工具（英文）</a><a href="mailto:{EMAIL}">联系我们</a></div><div>© 2026 ShopPhoto Kit</div></footer></body></html>'
        if slug in LOCALES:
            n, o = (("价格","激活"), ("服务条款","隐私政策","退款政策","全部工具（英文）","联系我们")) if slug == "zh" else (_T[slug]["nav"], _T[slug]["foot"])
            h = h.replace('lang="en"', 'lang="' + LOCALES[slug] + '"', 1)
            h = re.sub(r"<nav>.*?</nav>", f'<nav><a href="#pro">{n[0]}</a><a href="#activate">{n[1]}</a><a href="/multi-marketplace-photos">English</a></nav>', h)
            t = f'</main><footer class="site"><div><a href="/terms">{o[0]}</a><a href="/privacy">{o[1]}</a><a href="/refund">{o[2]}</a><a href="/">{o[3]}</a><a href="mailto:{EMAIL}">{o[4]}</a></div><div>© 2026 ShopPhoto Kit</div></footer></body></html>'
        f.write(h + body + t)
import datetime, re, subprocess
# lastmod: keep the committed date unless the page itself changed (header/footer edits don't count).
# Works in shallow clones, where git history isn't available.
def _core(t): return re.sub(r"<footer.*?</footer>|<header.*?</header>", "", t, flags=re.S)
def _head(f):
    r=subprocess.run(["git","-C",root,"show","HEAD:"+f],capture_output=True,text=True)
    return r.stdout if r.returncode==0 else None
_old=dict(re.findall(r"<loc>(.*?)</loc><lastmod>(.*?)</lastmod>", open(os.path.join(root,"sitemap.xml")).read()))
def lastmod(u,f):
    h=_head(f)
    if h is not None and u in _old and _core(h)==_core(open(os.path.join(root,f)).read()): return _old[u]
    return datetime.date.today().isoformat()
files=[("https://shopphotokit.net/","index.html")]+[(f"https://shopphotokit.net/{k}",k+".html") for k in pages]
open(os.path.join(root,"sitemap.xml"),"w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+"".join(f"  <url><loc>{u}</loc><lastmod>{lastmod(u,f)}</lastmod></url>\n" for u,f in files)+"</urlset>\n")
open(os.path.join(root,"robots.txt"),"w").write("User-agent: *\nAllow: /\n\nSitemap: https://shopphotokit.net/sitemap.xml\n")
print("ok")
