"""Generates the site's HTML pages (index, blog, posts, contact, thanks).

Edit the content in this file, then run from the repo root:

    python scripts/build.py

Shared header, footer and <head> live in one place here, so every page stays
consistent. resume.html is hand-written and not generated.
"""
import sys, html
from pathlib import Path

ROOT = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent

SITE = "https://drakethorne.com"
OG_IMAGE = SITE + "/src/images/og-card.png"  # re-render from scripts/og-card.html
CONTACT_EMAIL = "contact@drakethorne.com"

# Contact form provider. Paste your Web3Forms access key here (from
# https://web3forms.com) and rebuild to switch the form over. The key is meant
# to be public, so it's fine in the HTML. Left empty, the form uses FormSubmit.
WEB3FORMS_KEY = "80cbadfb-6112-45a7-960c-d12bc4d02698"

POSTS = [
    dict(slug="graceful-traffic-draining-in-evpn-vxlan-fabrics", cat="networking",
         date="2026-05-01", nice="May 1, 2026", short="01 May 2026",
         title="Graceful Traffic Draining in EVPN VXLAN Fabrics",
         desc="A practical guide to traffic draining in EVPN VXLAN fabrics using Juniper Mist."),
    dict(slug="managing-amazon-elastic-container-registry-authentication-in-kubernetes-clusters", cat="kubernetes",
         date="2026-04-30", nice="Apr 30, 2026", short="30 Apr 2026",
         title="Managing Amazon Elastic Container Registry Authentication in Kubernetes Clusters",
         desc="A walkthrough of how I set up AWS ECR authentication for Kubernetes clusters."),
    dict(slug="running-image-swapper-&-cache-workloads-on-kubernetes", cat="kubernetes",
         date="2026-04-29", nice="Apr 29, 2026", short="29 Apr 2026",
         title="Running Image Swapper & Cache Workloads on Kubernetes",
         desc="A guide to deploying and managing image swapper and cache workloads on Kubernetes."),
    dict(slug="migrating-dhcp-services-with-zero-downtime", cat="networking",
         date="2026-04-29", nice="Apr 29, 2026", short="29 Apr 2026",
         title="Migrating DHCP Services with Zero Downtime",
         desc="A guide to migrating DHCP services while maintaining network connectivity."),
]

e = html.escape


def head(title, desc, url, css, og_type="website", image=OG_IMAGE, extra=""):
    img = (f'\n    <meta property="og:image" content="{image}">'
           f'\n    <meta property="og:image:width" content="1200">'
           f'\n    <meta property="og:image:height" content="630">'
           f'\n    <meta name="twitter:image" content="{image}">')
    card = "summary_large_image"
    return f"""<!DOCTYPE html>
<html lang="en">

<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{e(title)}</title>

    <script>
        (function () {{
            try {{
                var t = localStorage.getItem('theme');
                if (t === 'light' || t === 'dark') document.documentElement.setAttribute('data-theme', t);
            }} catch (e) {{}}
        }})();
    </script>

    <link rel="icon" type="image/png" sizes="32x32" href="/src/images/favicon-32.png">
    <link rel="icon" type="image/png" sizes="192x192" href="/src/images/icon-192.png">
    <link rel="apple-touch-icon" href="/src/images/apple-touch-icon.png">
    <meta name="theme-color" content="#f7f7f9" media="(prefers-color-scheme: light)">
    <meta name="theme-color" content="#070708" media="(prefers-color-scheme: dark)">

    <meta name="description" content="{e(desc)}">
    <meta property="og:title" content="{e(title)}">
    <meta property="og:description" content="{e(desc)}">
    <meta property="og:url" content="{url}">
    <meta property="og:type" content="{og_type}">{img}
    <meta name="twitter:card" content="{card}">
    <meta name="twitter:title" content="{e(title)}">
    <meta name="twitter:description" content="{e(desc)}">{extra}

    <link rel="preload" href="/src/fonts/newsreader-normal-400-500.woff2" as="font" type="font/woff2" crossorigin>
    <link rel="preload" href="/src/fonts/ibm-plex-sans-normal-400-600.woff2" as="font" type="font/woff2" crossorigin>
    <link rel="stylesheet" href="{css}">
</head>
"""


def header(current):
    def link(href, text, key):
        cur = ' aria-current="page"' if key == current else ""
        return f'<a href="{href}"{cur}>{text}</a>'
    return f"""
<body>
    <div class="wrap">
        <header class="site-header">
            <a href="/" class="wordmark">Drake Thorne</a>
            <nav class="site-nav" aria-label="Main">
                <span class="nav-soon" aria-disabled="true">Writing <span class="soon">soon</span></span>
                {link("/contact", "Contact", "contact")}
                <a class="nav-resume" href="/resume">Resume</a>
                <button class="theme-toggle" type="button" aria-label="Toggle theme">
                    <svg class="icon-moon" viewBox="0 0 24 24" fill="none" aria-hidden="true">
                        <path d="M20 14.5A8.5 8.5 0 1 1 9.5 4a7 7 0 0 0 10.5 10.5Z" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round" />
                    </svg>
                    <svg class="icon-sun" viewBox="0 0 24 24" fill="none" aria-hidden="true">
                        <circle cx="12" cy="12" r="4" stroke="currentColor" stroke-width="1.6" />
                        <path d="M12 2v2M12 20v2M4.2 4.2l1.4 1.4M18.4 18.4l1.4 1.4M2 12h2M20 12h2M4.2 19.8l1.4-1.4M18.4 5.6l1.4-1.4" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" />
                    </svg>
                </button>
            </nav>
        </header>
"""


def footer(js, links=True):
    if not links:
        return f"""
        <footer class="site-footer">
            <span>&copy; 2026 Drake Thorne</span>
        </footer>
    </div>

    <script src="{js}"></script>
</body>

</html>
"""
    return f"""
        <footer class="site-footer">
            <span>&copy; 2026 Drake Thorne</span>
            <ul>
                <li><a href="https://github.com/drake-thorne" rel="noopener noreferrer">GitHub</a></li>
                <li><a href="https://linkedin.com/in/drakethorne" rel="noopener noreferrer">LinkedIn</a></li>
                <li><a href="mailto:contact@drakethorne.com">Email</a></li>
                <li><a href="/resume">Resume</a></li>
            </ul>
        </footer>
    </div>

    <script src="{js}"></script>
</body>

</html>
"""


def post_item(p, full=False, indent=" " * 20):
    tag = f'\n{indent}        <span class="post-tag label">{p["cat"]}</span>' if full else ""
    attr = f' data-category="{p["cat"]}"' if full else ""
    return f"""{indent}<li{attr}>
{indent}    <a class="post-link" href="/blog/{p["slug"]}">
{indent}        <time datetime="{p["date"]}">{p["short"]}</time>
{indent}        <span class="post-title">{e(p["title"])}</span>
{indent}        <span class="post-excerpt">{e(p["desc"])}</span>{tag}
{indent}    </a>
{indent}</li>"""


# ---------- index.html ----------
recent = "\n".join(post_item(p) for p in POSTS[:3])
index = head("Drake Thorne — Senior Platform Engineer",
             "Drake Thorne is a senior platform engineer working across networks, infrastructure and automation.",
             "https://drakethorne.com", "src/css/styles.css",
             extra='\n    <meta name="google-site-verification" content="jUsBLNMOKr6mCo3YHFo3ShooBZ_VZwsmLevdWnRwPqk" />'
             ) + header("home") + f"""
        <main>
            <section class="hero">
                <div class="hero-text">
                    <span class="label">Senior Platform Engineer &middot; Nine Entertainment</span>
                    <h1><span>Drake</span><span>Thorne<span class="dot">.</span></span></h1>
                    <p class="lede">I build and look after the networks and infrastructure behind Australia&rsquo;s
                        leading media company, and I&rsquo;m always looking for the next part of it to <em>automate</em>.</p>
                    <div class="hero-actions">
                        <a class="button" href="/contact">Get in touch <span aria-hidden="true">&rarr;</span></a>
                        <a href="/resume">Read my resume</a>
                    </div>
                </div>
                <figure class="hero-photo">
                    <span class="photo-clip"><img src="src/images/IMG_6562.jpg" alt="Drake Thorne standing on coastal rocks with the ocean behind" width="1536" height="2048"></span>
                </figure>
            </section>

            <section class="trace" aria-labelledby="trace-h">
                <div class="trace-head">
                    <h2 id="trace-h" class="label">Trace</h2>
                    <p class="label">How this page reached you, timed by your browser just now</p>
                </div>
                <ol class="trace-hops">
                    <li data-hop="you"><span class="hop-name">You</span><span class="hop-ms">origin</span></li>
                    <li data-hop="dns"><span class="hop-name">DNS lookup</span><span class="hop-ms">&middot;&middot;&middot;</span></li>
                    <li data-hop="tcp"><span class="hop-name">TCP handshake</span><span class="hop-ms">&middot;&middot;&middot;</span></li>
                    <li data-hop="tls"><span class="hop-name">TLS</span><span class="hop-ms">&middot;&middot;&middot;</span></li>
                    <li data-hop="ttfb"><span class="hop-name">First byte</span><span class="hop-ms">&middot;&middot;&middot;</span></li>
                    <li data-hop="host"><span class="hop-name">drakethorne.com</span><span class="hop-ms">&middot;&middot;&middot;</span></li>
                </ol>
            </section>

            <section class="row" aria-labelledby="about-h">
                <h2 id="about-h" class="label">About</h2>
                <div class="row-body">
                    <p>I&rsquo;m a <strong>Senior Platform Engineer</strong> at <strong>Nine Entertainment</strong>,
                        where I look after automation across our network and infrastructure platforms.</p>
                    <p>The part I enjoy most is where infrastructure and automation meet; using DevOps
                        practices to make networks and systems simpler, more repeatable, and easier to change.</p>
                </div>
            </section>

            <section class="row" aria-labelledby="stack-h">
                <h2 id="stack-h" class="label">Stack</h2>
                <div class="stack row-body">
                    <div>
                        <h3>Networking</h3>
                        <ul>
                            <li>Cisco<span>IOS, NX-OS, NDFC</span></li>
                            <li>Juniper<span>Junos, EVO, Mist</span></li>
                            <li>BGP &amp; OSPF</li>
                            <li>EVPN-VXLAN</li>
                            <li>Multicast</li>
                            <li>Fortinet</li>
                        </ul>
                    </div>
                    <div>
                        <h3>DevOps</h3>
                        <ul>
                            <li>Ansible<span>AWX, NetBox</span></li>
                            <li>Terraform<span>OpenTofu</span></li>
                            <li>Kubernetes<span>EKS</span></li>
                            <li>AWS</li>
                            <li>GitHub Actions</li>
                        </ul>
                    </div>
                    <div>
                        <h3>Development</h3>
                        <ul>
                            <li>Python</li>
                            <li>Bash</li>
                        </ul>
                    </div>
                </div>
            </section>
        </main>
""" + footer("src/js/script.js").replace('<script src="src/js/script.js"></script>', '<script src="src/js/script.js"></script>\n    <script src="src/js/trace.js"></script>')

# ---------- blog.html ----------
cats = sorted({p["cat"] for p in POSTS})
filters = '\n'.join(
    f'                <button class="filter" type="button" data-filter="{c}" aria-pressed="false">{c}</button>'
    for c in cats)
all_posts = "\n".join(post_item(p, full=True, indent=" " * 16) for p in POSTS)
blog = head("Writing — Drake Thorne",
            "Notes on network automation, Kubernetes and things learned on the job.",
            "https://drakethorne.com/blog", "src/css/styles.css",
            extra='\n    <meta name="robots" content="noindex">') + header("blog") + f"""
        <main class="narrow">
            <section class="page-head">
                <h1>Writing</h1>
                <p class="lede">Notes from the day job: networks, Kubernetes, and the automation in between.</p>
            </section>

            <div class="filters" role="group" aria-label="Filter by topic">
                <button class="filter" type="button" data-filter="all" aria-pressed="true">All</button>
{filters}
            </div>

            <ul class="posts posts--full">
{all_posts}
            </ul>
        </main>
""" + footer("src/js/script.js")

# ---------- posts ----------
def article(p):
    url = f"https://drakethorne.com/blog/{p['slug']}"
    return head(f"{p['title']} — Drake Thorne", p["desc"], url, "../src/css/styles.css",
                og_type="article",
                # Posts are placeholders until Writing launches: keep them out of search.
                extra='\n    <meta name="robots" content="noindex">') + header("blog") + f"""
        <main class="narrow">
            <article>
                <header class="page-head">
                    <a class="back" href="/blog">&larr; Writing</a>
                    <div class="article-meta label">
                        <span>{p["cat"]}</span>
                        <time datetime="{p["date"]}">{p["nice"]}</time>
                    </div>
                    <h1>{e(p["title"])}</h1>
                    <p class="lede">{e(p["desc"])}</p>
                </header>

                <div class="prose">
                    <p>I'll write more on this later lol</p>
                    <pre><code># CLI commands go here
echo "Hello World"</code></pre>
                </div>
            </article>
        </main>
""" + footer("../src/js/script.js")

# ---------- contact.html ----------
def contact_form():
    """Form markup for whichever provider is configured.

    Without JavaScript the form posts straight to the provider, which redirects
    to /thanks. With JavaScript (src/js/contact.js) it sends in the background
    with a timeout, and on failure shows the visitor a mailto fallback instead of
    a provider error page.
    """
    subject = "New message from drakethorne.com"
    if WEB3FORMS_KEY:
        endpoint = "https://api.web3forms.com/submit"
        hidden = f"""
                    <input type="hidden" name="access_key" value="{e(WEB3FORMS_KEY)}">
                    <input type="hidden" name="subject" value="{subject}">
                    <input type="hidden" name="from_name" value="drakethorne.com">
                    <input type="hidden" name="redirect" value="{SITE}/thanks">
                    <input type="checkbox" name="botcheck" class="visually-hidden" tabindex="-1" autocomplete="off" aria-hidden="true">"""
        attrs = f'action="{endpoint}" method="POST" data-provider="web3forms" data-endpoint="{endpoint}"'
    else:
        attrs = (f'action="https://formsubmit.co/{CONTACT_EMAIL}" method="POST" data-provider="formsubmit" '
                 f'data-endpoint="https://formsubmit.co/ajax/{CONTACT_EMAIL}"')
        hidden = f"""
                    <input type="hidden" name="_subject" value="{subject}">
                    <input type="hidden" name="_captcha" value="true">
                    <input type="hidden" name="_next" value="{SITE}/thanks">
                    <input type="text" name="_honey" class="visually-hidden" tabindex="-1" autocomplete="off" aria-hidden="true">"""
    return f"""
                <form class="form" id="contact-form" {attrs} data-email="{CONTACT_EMAIL}">{hidden}

                    <div class="field">
                        <label class="label" for="name">Name</label>
                        <input type="text" id="name" name="name" autocomplete="name" required>
                    </div>
                    <div class="field">
                        <label class="label" for="email">Email</label>
                        <input type="email" id="email" name="email" autocomplete="email" required>
                    </div>
                    <div class="field">
                        <label class="label" for="message">Message</label>
                        <textarea id="message" name="message" rows="7" required></textarea>
                    </div>
                    <button type="submit" class="button">Send message <span aria-hidden="true">&rarr;</span></button>
                    <p class="form-status" id="form-status" role="status" aria-live="polite" hidden></p>
                </form>"""


contact = head("Contact — Drake Thorne",
               "Get in touch with Drake Thorne.",
               SITE + "/contact", "src/css/styles.css") + header("contact") + f"""
        <main class="narrow">
            <section class="page-head">
                <h1>Get in touch</h1>
                <p class="lede">Projects, opportunities, or something you're building. I read everything
                    and reply to most of it.</p>
            </section>

            <div class="contact-grid">{contact_form()}

                <aside>
                    <h2 class="label">Or directly</h2>
                    <ul class="aside-list">
                        <li><a href="mailto:{CONTACT_EMAIL}">{CONTACT_EMAIL}</a></li>
                        <li><a href="https://linkedin.com/in/drakethorne" rel="noopener noreferrer">LinkedIn</a></li>
                    </ul>
                </aside>
            </div>
        </main>
""" + footer("src/js/script.js").replace('<script src="src/js/script.js"></script>',
                                     '<script src="src/js/script.js"></script>\n    <script src="src/js/contact.js"></script>')

# ---------- thanks.html ----------
thanks = head("Message sent — Drake Thorne",
              "Your message has been sent to Drake Thorne.",
              "https://drakethorne.com/thanks", "src/css/styles.css",
              extra='\n    <meta name="robots" content="noindex">') + header("") + """
        <main class="narrow">
            <section class="page-head">
                <h1>Message sent.</h1>
                <p class="lede">Thanks for reaching out. I'll get back to you soon.</p>
                <a href="/" class="button">Back home</a>
            </section>
        </main>
""" + footer("src/js/script.js")

out = {"index.html": index, "blog.html": blog, "contact.html": contact, "thanks.html": thanks}
for p in POSTS:
    out[f"blog/{p['slug']}.html"] = article(p)
for name, text in out.items():
    (ROOT / name).write_text(text, encoding="utf-8", newline="\n")
    print("wrote", name)
