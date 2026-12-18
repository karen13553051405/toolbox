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
FOOT = """</main><footer class="site"><div><a href="/pricing">Pricing</a><a href="/terms">Terms</a><a href="/privacy">Privacy</a><a href="/refund">Refunds</a><a href="/about">Contact</a></div><div>© 2026 ShopPhoto Kit</div></footer></body></html>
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
for slug,(title,desc,cls,body) in pages.items():
    with open(os.path.join(root, slug + ".html"), "w") as f:
        f.write(HEAD.format(title=title, desc=desc, cls=cls, slug=slug) + body + FOOT)
import datetime
today=datetime.date.today().isoformat()
urls=["https://shopphotokit.net/"]+[f"https://shopphotokit.net/{k}" for k in pages]
open(os.path.join(root,"sitemap.xml"),"w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+"".join(f"  <url><loc>{u}</loc><lastmod>{today}</lastmod></url>\n" for u in urls)+"</urlset>\n")
open(os.path.join(root,"robots.txt"),"w").write("User-agent: *\nAllow: /\n\nSitemap: https://shopphotokit.net/sitemap.xml\n")
print("ok")
