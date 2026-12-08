// Self-contained SVG glyphs keep equations readable offline and in closed answers.
const fs=require('node:fs');
const {mathjax}=require('mathjax-full/js/mathjax.js');
const {TeX}=require('mathjax-full/js/input/tex.js');
const {SVG}=require('mathjax-full/js/output/svg.js');
const {liteAdaptor}=require('mathjax-full/js/adaptors/liteAdaptor.js');
const {RegisterHTMLHandler}=require('mathjax-full/js/handlers/html.js');
const {AllPackages}=require('mathjax-full/js/input/tex/AllPackages.js');
const adaptor=liteAdaptor();RegisterHTMLHandler(adaptor);
const doc=mathjax.document('',{InputJax:new TeX({packages:AllPackages}),OutputJax:new SVG({fontCache:'none'})});
const result={};
for(const tex of JSON.parse(fs.readFileSync(0,'utf8'))){
  const svg=adaptor.outerHTML(doc.convert(tex,{display:false}));
  if(/data-mjx-error|merror|fill="red"/.test(svg))throw new Error('Invalid mathematics: '+tex);
  result[tex]=svg;
}
process.stdout.write(JSON.stringify(result));
