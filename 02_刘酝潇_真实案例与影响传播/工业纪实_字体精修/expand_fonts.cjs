const fs = require('node:fs');
const {eotToTtf} = require('mtx-decompressor');
for (const file of process.argv.slice(2)) {
  const result = eotToTtf(fs.readFileSync(file));
  fs.writeFileSync(file+'.ttf', result.ttf || result.font || result);
}
