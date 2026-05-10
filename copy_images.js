const fs = require('fs');
const path = require('path');

const src = "C:\\Users\\cak18\\.gemini\\antigravity\\brain\\a5cd4e75-c37e-44df-9331-dd195b0d5ac7\\gonarvi_favicon_1778392499760.png";
const destDir = "e:/AntiGravity Folders n Projects/GoNarvi/";

fs.copyFileSync(src, path.join(destDir, "favicon.png"));
fs.copyFileSync(src, path.join(destDir, "og-image.png"));

console.log("Images copied.");
