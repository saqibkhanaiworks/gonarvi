import os

template = """<!DOCTYPE html>
<html lang="en" class="dark">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{title} | GoNarvi</title>
    <meta name="description" content="{desc}">
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap" rel="stylesheet">
    <link rel="stylesheet" href="../styles.css">
</head>
<body>
    <header class="navbar">
        <div class="container nav-content">
            <a href="../index.html" class="logo">
                <div class="logo-icon"></div>
                Go<span>Narvi</span>
            </a>
            <nav class="nav-links">
                <a href="../index.html#how-we-deliver">How We Deliver</a>
                <a href="../index.html#why-gonarvi">Why Us</a>
                <a href="index.html">Blog</a>
            </nav>
            <div class="nav-actions">
                <a href="../index.html#client-form" class="btn btn-primary">Start My Pipeline</a>
            </div>
        </div>
    </header>

    <div class="blog-header">
        <div class="container">
            <div class="badge">Growth Insights</div>
            <h1>{title}</h1>
        </div>
    </div>

    <main class="blog-content">
        {content}
        <div class="callout mt-5 text-center">
            <h3>Stop Reading. Start Scaling.</h3>
            <p>Tell us exactly who you want to pitch, and we'll build your pipeline.</p>
            <a href="../index.html#client-form" class="btn btn-primary btn-lg mt-3">Build My Client Pipeline</a>
        </div>
    </main>

    <footer class="footer mt-5">
        <div class="container footer-bottom text-center text-muted">
            <p>&copy; 2026 GoNarvi. All rights reserved.</p>
        </div>
    </footer>
</body>
</html>
"""

blogs = [
    {
        "filename": "how-recruitment-agencies-get-clients-in-2026.html",
        "title": "How recruitment agencies get clients in 2026",
        "desc": "The landscape has shifted. See exactly how top performers are pivoting to intent-based targeting.",
        "content": "<p class='lead'>The days of blindly blasting generic emails to a list of 'HR Managers' you bought from a data broker are officially over. In 2026, client acquisition in staffing demands intent-based targeting.</p><h2>The Intent-Based Pivot</h2><p>Agencies that are rapidly acquiring clients today are looking for specific signals. Did the company just announce a Series A? Did their VP of Engineering just leave? By targeting these 'Bleeding Neck' scenarios, agencies can provide help exactly when it is needed.</p><h2>The Value Narrative</h2><p>If your pitch is 'We have a great database of candidates', you will be ignored. Your pitch must be 'We can reduce your time-to-hire by 40% and save you $50,000 in lost productivity over the next 3 months'. Lead with business value, not recruitment features.</p>"
    },
    {
        "filename": "best-ways-to-get-hiring-clients.html",
        "title": "Best ways to get hiring clients",
        "desc": "A breakdown of outbound vs inbound vs networking for scaling recruitment agencies.",
        "content": "<p class='lead'>When deciding how to acquire hiring clients, you generally have three paths: Inbound (SEO, Content), Networking (Referrals, Events), and Outbound (Cold Email, Calling). Which is best?</p><h2>The Breakdown</h2><ul><li><strong>Networking:</strong> High conversion rate, but impossible to scale predictably. You cannot 'force' a referral.</li><li><strong>Inbound:</strong> Highly profitable and scalable, but takes 6-12 months to see any ROI.</li><li><strong>Outbound:</strong> Fast execution, immediately scalable, and highly predictable if done correctly.</li></ul><h2>The Verdict</h2><p>For 95% of recruitment agencies looking to scale revenue in the next 90 days, Outbound Sales is the only viable engine. Once the outbound engine is printing meetings, you can reinvest profits into Inbound marketing for the long term.</p>"
    },
    {
        "filename": "why-recruiters-fail-at-sales.html",
        "title": "Why recruiters fail at sales",
        "desc": "Sourcing candidates and hunting for clients require completely different skill sets.",
        "content": "<p class='lead'>You are incredible at sourcing passive technical talent and convincing them to take a new role. So why is getting a company to hire you so difficult? Because they are two completely different games.</p><h2>B2C vs B2B</h2><p>Recruiting a candidate is often similar to B2C sales—it is highly emotional, life-changing, and individual-focused. Selling recruitment services to a company is pure B2B sales. It requires navigating gatekeepers, building business cases, and managing a 3-month sales sequence.</p><h2>The Solution</h2><p>Stop forcing your top recruiters to do cold outbound sales. Their time is too valuable. Delegate B2B client acquisition to a dedicated Outbound team (like GoNarvi) so your recruiters can focus on what generates revenue: closing candidates.</p>"
    },
    {
        "filename": "cold-email-strategy-for-recruitment-agencies.html",
        "title": "Cold email strategy for recruitment agencies",
        "desc": "The exact templates and frameworks that convert cold suspects into retained searches.",
        "content": "<p class='lead'>Cold email is NOT dead. But lazy, automated, untargeted cold email has been dead for years. To win via email in 2026, you need infrastructure.</p><h2>Domain Reputation is Everything</h2><p>If you use your primary domain (e.g. name@youragency.com) to send 500 emails a day, you will ruin your primary domain's reputation. Always buy secondary domains (e.g. name@youragency-global.com) expressly for outbound marketing.</p><h2>The Framework</h2><p>Never pitch on the first email. The goal of the first email is simply to elicit a response. Use a framework like: 1) Personal observation, 2) The problem you solve, 3) A low-friction Call to Action (e.g., 'Worth a brief chat next Tuesday?'). Follow up at least 6 times before giving up.</p>"
    },
    {
        "filename": "how-to-build-a-client-pipeline.html",
        "title": "How to build a client pipeline",
        "desc": "Stop chasing the next deal and start building a predictable, measurable commercial engine.",
        "content": "<p class='lead'>A healthy client pipeline means you know exactly how many emails you need to send to get 1 meeting, and how many meetings to get 1 signed contract. It turns your agency from an art into math.</p><h2>Step 1: The Total Addressable Market (TAM)</h2><p>Define exactly who you sell to. If your answer is 'We recruit for anyone in tech', your pipeline will be chaotic. Niche down. 'We recruit React developers for FinTech start-ups in London'.</p><h2>Step 2: The Machine</h2><p>Sourcing contacts, enriching data, writing copy, setting up mailboxes, handling replies... it's a full-time job. You must either hire a full-time SDR or use a Done-For-You service to manage the pipeline daily so it never runs dry.</p>"
    },
    {
        "filename": "b2b-sales-for-staffing-firms.html",
        "title": "B2B sales for staffing firms",
        "desc": "Staffing services are high-trust B2B purchases. Learn the fundamentals of B2B client acquisition.",
        "content": "<p class='lead'>Staffing isn't a transactional purchase. It's an enterprise B2B sales cycle. You aren't selling a $50 software subscription; you're selling a $20,000+ placement fee.</p><h2>Multi-threading</h2><p>If you only talk to the HR Director, you run the risk of losing out if they leave or if the CTO vetoes their budget. You must 'multi-thread' your deals by interacting with Human Resources, the specific Hiring Manager, and the C-Suite executive simultaneously.</p><h2>Follow Up Consistently</h2><p>80% of sales require 5 follow-up calls after the meeting. 44% of salespeople give up after 1 follow-up. The math is simple: to win in B2B staffing sales, you must be relentlessly persistent in delivering value to your prospects.</p>"
    },
    {
        "filename": "how-to-get-us-clients-from-india.html",
        "title": "How to get US clients from India",
        "desc": "The definitive guide to offshore agencies penetrating the highly lucrative US hiring market.",
        "content": "<p class='lead'>The labor arbitrage between India and the US provides a massive opportunity for Indian recruitment agencies, but penetrating the US market requires immense trust-building.</p><h2>Positioning is Key</h2><p>You cannot compete on 'we are cheaper'. You must compete on 'we are faster and have access to better global talent pools'. US clients don't want cheap recruitment; they want effective recruitment.</p><h2>Operational Excellence</h2><p>To succeed outbound, your English copy must be flawless, your emails must arrive perfectly formatted in US time zones, and your LinkedIn profiles must look like global enterprise consultants. Partnering with a specialized outbound agency can immediately bridge this trust gap.</p>"
    },
    {
        "filename": "scaling-a-recruitment-agency.html",
        "title": "Scaling a recruitment agency to 10L/month",
        "desc": "The math and mechanics behind hitting massive revenue milestones consistently.",
        "content": "<p class='lead'>Scaling past initial revenue milestones relies entirely on replacing the founder in the day-to-day operations. You cannot hit $1M+ ARR if the founder is still cold calling prospects.</p><h2>The Metrics that Matter</h2><p>To scale, you need to know your numbers: What is your Meeting-to-Close ratio? What is your Average Placement Value (APV)? If your APV is $15k, and you close 1 out of 5 meetings, you know that 1 meeting is mathematically worth $3,000.</p><h2>Investing in Acquisition</h2><p>Once you know the math, client acquisition becomes a simple ROI calculation. You invest in outbound SDR services (like GoNarvi) to purchase meetings because every $1 invested returns $5+ in placement fees. This is the only way to scale exponentially.</p>"
    },
    {
        "filename": "recruitment-agency-growth-mistakes.html",
        "title": "Recruitment agency growth mistakes",
        "desc": "The 5 most common errors founders make when trying to move past the $500k ARR mark.",
        "content": "<p class='lead'>Growth stalls for almost all agencies around the mid-six-figure mark. Here are the fatal mistakes that cause it.</p><h2>1. Not Specializing</h2><p>Generalist agencies drown in sea of competition. Specialist agencies command higher fees and are easier to prospect for.</p><h2>2. Reliance on Referrals</h2><p>Referrals cap out. If you cannot predictably generate cold meetings, your business is a ticking time bomb built on the goodwill of current clients.</p><h2>3. Founder as Chief SDR</h2><p>A founder's time is worth $500/hr. If you are doing manual LinkedIn outreach (a $20/hr task), you are destroying your own unit economics. Delegate client acquisition immediately.</p>"
    },
    {
        "filename": "sdr-vs-in-house-sales-for-recruiters.html",
        "title": "SDR vs in-house sales for recruiters",
        "desc": "Should you hire an internal SDR or outsource to a specialized agency? An analytical breakdown.",
        "content": "<p class='lead'>The debate is as old as the industry itself. Do you build an internal sales team, or do you hire an outsourced client acquisition partner?</p><h2>The Internal Build</h2><p>Pros: Complete control, they sit in your office. Cons: You have to train them, buy them software ($1000/mo), manage them daily, and if they quit in 6 months, you start over. It is high risk and very slow to see ROI.</p><h2>The Outsourced Partner</h2><p>Pros: Immediate execution, zero training time, predictable costs, and leveraging an agency's existing expensive tech stack and expertise. For roughly the cost of a junior employee's base salary, you get a fully managed revenue engine. For 90% of growing agencies, outsourcing is the superior mathematical choice.</p>"
    }
]

import os
os.makedirs("e:/AntiGravity Folders n Projects/GoNarvi/blog", exist_ok=True)

for blog in blogs:
    path = f"e:/AntiGravity Folders n Projects/GoNarvi/blog/{blog['filename']}"
    html = template.replace("{title}", blog["title"]).replace("{desc}", blog["desc"]).replace("{content}", blog["content"])
    with open(path, "w", encoding="utf-8") as f:
        f.write(html)
    print(f"Generated {blog['filename']}")
