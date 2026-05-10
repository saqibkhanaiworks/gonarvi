const fs = require('fs');
const path = require('path');

function walkDir(dir, callback) {
    fs.readdirSync(dir).forEach(f => {
        let dirPath = path.join(dir, f);
        let isDirectory = fs.statSync(dirPath).isDirectory();
        isDirectory ? 
            walkDir(dirPath, callback) : callback(path.join(dir, f));
    });
}

let count = 0;
walkDir('e:/AntiGravity Folders n Projects/GoNarvi', function(filePath) {
    if (filePath.endsWith('.html')) {
        let content = fs.readFileSync(filePath, 'utf8');
        content = content.replace(/work@gonarvi\.com/g, 'work@gonarvi.online');
        content = content.replace(/<a href="\/#offer">Pricing<\/a>/g, '<a href="/#contact">Contact Us</a>');
        fs.writeFileSync(filePath, content, 'utf8');
        count++;
    }
});

console.log(`Updated ${count} HTML files.`);
