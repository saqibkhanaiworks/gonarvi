import os
import glob

html_files = glob.glob("e:/AntiGravity Folders n Projects/GoNarvi/**/*.html", recursive=True)

for file in html_files:
    with open(file, 'r', encoding='utf-8') as f:
        content = f.read()

    # Navbar links
    content = content.replace('href="../index.html"', 'href="/"')
    content = content.replace('href="index.html"', 'href="/"')
    
    # Internal links
    content = content.replace('href="../index.html#', 'href="/#')
    content = content.replace('href="index.html#', 'href="/#')
    
    # CSS & JS
    content = content.replace('href="../styles.css"', 'href="/styles.css"')
    content = content.replace('href="styles.css"', 'href="/styles.css"')
    content = content.replace('src="../main.js"', 'src="/main.js"')
    content = content.replace('src="main.js"', 'src="/main.js"')
    
    # Blog Links in Navbar and Footer
    content = content.replace('href="../blog/index.html"', 'href="/blog/"')
    content = content.replace('href="blog/index.html"', 'href="/blog/"')
    
    # SEO links in footer
    content = content.replace('href="seo/client-acquisition', 'href="/seo/client-acquisition')
    content = content.replace('href="seo/lead-generation', 'href="/seo/lead-generation')
    content = content.replace('href="seo/outbound-sales', 'href="/seo/outbound-sales')
    
    # The blog index specific links
    if 'blog\\index.html' in file or 'blog/index.html' in file:
        # these are the blog cards hrefs
        content = content.replace('href="how-recruitment-agencies', 'href="/blog/how-recruitment-agencies')
        content = content.replace('href="best-ways', 'href="/blog/best-ways')
        content = content.replace('href="why-recruiters', 'href="/blog/why-recruiters')
        content = content.replace('href="cold-email', 'href="/blog/cold-email')
        content = content.replace('href="how-to-build', 'href="/blog/how-to-build')
        content = content.replace('href="b2b-sales', 'href="/blog/b2b-sales')
        content = content.replace('href="how-to-get', 'href="/blog/how-to-get')
        content = content.replace('href="scaling-a-', 'href="/blog/scaling-a-')
        content = content.replace('href="recruitment-agency-growth', 'href="/blog/recruitment-agency-growth')
        content = content.replace('href="sdr-vs', 'href="/blog/sdr-vs')

    with open(file, 'w', encoding='utf-8') as f:
        f.write(content)

print(f"Updated {len(html_files)} files to use absolute paths.")
