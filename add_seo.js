const fs = require('fs');
const path = require('path');

const domain = "https://gonarvi.online"; // Assuming the domain based on email
const baseDir = "e:/AntiGravity Folders n Projects/GoNarvi";

const sitemapUrls = [];

function walkDir(dir, callback) {
    fs.readdirSync(dir).forEach(f => {
        let dirPath = path.join(dir, f);
        let isDirectory = fs.statSync(dirPath).isDirectory();
        isDirectory ? 
            walkDir(dirPath, callback) : callback(path.join(dir, f));
    });
}

walkDir(baseDir, function(filePath) {
    if (filePath.endsWith('.html') && !filePath.includes('404.html')) {
        let content = fs.readFileSync(filePath, 'utf8');
        
        // Extract title and description for specific meta tags
        let titleMatch = content.match(/<title>(.*?)<\/title>/);
        let descMatch = content.match(/<meta name="description" content="(.*?)">/);
        
        let title = titleMatch ? titleMatch[1] : "GoNarvi | B2B Recruitment Agency Clients";
        let desc = descMatch ? descMatch[1] : "We deliver hiring clients fully done-for-you.";

        // Calculate relative URL path
        let relativePath = filePath.replace(baseDir, "").replace(/\\/g, "/");
        // Remove .html for clean URL if not index.html at root
        let canonicalUrl = domain + relativePath;
        if (canonicalUrl.endsWith("index.html")) {
            canonicalUrl = canonicalUrl.replace("index.html", "");
        } else if (canonicalUrl.endsWith(".html")) {
            canonicalUrl = canonicalUrl.replace(".html", "");
        }
        
        sitemapUrls.push(canonicalUrl);

        // Generate meta tags
        const metaTags = `
    <!-- Favicon -->
    <link rel="icon" type="image/png" href="/favicon.png">
    <!-- Open Graph / Facebook -->
    <meta property="og:type" content="website">
    <meta property="og:url" content="${canonicalUrl}">
    <meta property="og:title" content="${title}">
    <meta property="og:description" content="${desc}">
    <meta property="og:image" content="${domain}/og-image.png">
    <!-- Twitter -->
    <meta property="twitter:card" content="summary_large_image">
    <meta property="twitter:url" content="${canonicalUrl}">
    <meta property="twitter:title" content="${title}">
    <meta property="twitter:description" content="${desc}">
    <meta property="twitter:image" content="${domain}/og-image.png">
`;

        // Inject meta tags just before </head>
        if (!content.includes('og:title')) {
            content = content.replace('</head>', metaTags + '</head>');
            fs.writeFileSync(filePath, content, 'utf8');
        }
    }
});

// Write sitemap.xml
let sitemapContent = `<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
`;
sitemapUrls.forEach(url => {
    sitemapContent += `  <url>\n    <loc>${url}</loc>\n    <lastmod>${new Date().toISOString().split('T')[0]}</lastmod>\n  </url>\n`;
});
sitemapContent += `</urlset>`;
fs.writeFileSync(path.join(baseDir, 'sitemap.xml'), sitemapContent, 'utf8');

// Write robots.txt
let robotsContent = `User-agent: *
Allow: /

Sitemap: ${domain}/sitemap.xml
`;
fs.writeFileSync(path.join(baseDir, 'robots.txt'), robotsContent, 'utf8');

console.log(`Injected SEO tags and generated sitemap with ${sitemapUrls.length} URLs.`);
