// MathJax for the site, and the hover text on symbols in equations.
// Each symbol's name and description come from javascripts/symbols.json, the table the Symbols page is also made from
// (scripts/mkdocs_hooks.py). After MathJax reads an equation, every letter in it that the table lists is marked
// (data-sym, on its mi element); hovering over a marked letter, or tapping it, shows its description.

const SITE = new URL('.', document.currentScript.src.replace(/javascripts\/[^/]*$/, ''));
let SYMBOLS = null;                                     //key (bold, letter, subscript) -> the table's entry
const symbolsReady = fetch(new URL('javascripts/symbols.json', SITE)).then(r => r.json()).then(table => {
  SYMBOLS = new Map(table.symbols.map((s, i) => [(s.bold ? 'b:' : 'i:') + s.mi + (s.sub ? '_' + s.sub : ''), [i, s]]));
  return table;
}).catch(() => { SYMBOLS = new Map(); });

function textOf(node) {                                 //the letters of a MathML node (its token nodes')
  let out = '';
  node.walkTree(n => { if (n.isToken && n.getText) out += n.getText(); });
  return out;
}

function markSymbols(math) {                            //mark each listed letter of one equation
  if (!SYMBOLS || !math.root) return;
  math.root.walkTree(node => {
    if (!node.isKind('mi')) return;
    const variant = node.attributes.get('mathvariant');
    const key = (variant === 'bold' || variant === 'bold-italic' ? 'b:' : 'i:') + textOf(node);
    const parent = node.parent;
    let found = null;
    if (parent && (parent.isKind('msub') || parent.isKind('msubsup')) && parent.childNodes[0] === node)
      found = SYMBOLS.get(key + '_' + textOf(parent.childNodes[1]));
    found = found || SYMBOLS.get(key);
    if (found) node.attributes.set('data-sym', String(found[0]));
  });
}

let mathLoaded;                                         //resolved when MathJax itself has loaded
const mathReady = new Promise(resolve => { mathLoaded = resolve; });

window.MathJax = {
  startup: {                                            //each page is typeset below, once the symbols table is in too
    typeset: false,
    ready() { MathJax.startup.defaultReady(); mathLoaded(); }
  },
  tex: {inlineMath: [['\\(', '\\)']], displayMath: [['\\[', '\\]']], processEscapes: true, processEnvironments: true},
  options: {
    ignoreHtmlClass: '.*|', processHtmlClass: 'arithmatex',
    renderActions: {                                    //after an equation is read (20), before it is drawn (150)
      symbols: [25, doc => { for (const math of doc.math) markSymbols(math); }, (math, doc) => markSymbols(math)]
    }
  }
};

function describe(index) {                              //the entry's text for this page (some letters differ by page)
  const s = [...SYMBOLS.values()].find(([i]) => String(i) === index)[1];
  const page = location.pathname.slice(new URL(SITE).pathname.length).replace(/\/(index\.html)?$/, '');
  const here = Object.keys(s.on || {}).find(where => page === where || page.startsWith(where + '/'));
  return {name: s.name, text: here ? s.on[here] : s.text};
}

let tip = null;
function showTip(target) {
  const {name, text} = describe(target.getAttribute('data-sym'));
  if (!tip) {
    tip = document.createElement('div');
    tip.className = 'symbol-tip';
    tip.setAttribute('role', 'tooltip');
    document.body.appendChild(tip);
  }
  tip.innerHTML = '';
  const head = document.createElement('strong');
  head.textContent = name;
  tip.append(head, document.createTextNode(' ' + text));
  tip.style.display = 'block';
  const box = target.getBoundingClientRect(), width = tip.offsetWidth;
  const left = Math.min(Math.max(8, box.left + box.width/2 - width/2), document.documentElement.clientWidth - width - 8);
  const above = box.top - tip.offsetHeight - 8;
  tip.style.left = (left + window.scrollX) + 'px';
  tip.style.top = ((above > 8 ? above : box.bottom + 8) + window.scrollY) + 'px';
}
function hideTip() { if (tip) tip.style.display = 'none'; }
const marked = event => event.target.closest ? event.target.closest('[data-sym]') : null;
document.addEventListener('mouseover', event => { const m = marked(event); if (m) showTip(m); });
document.addEventListener('mouseout', event => { if (marked(event)) hideTip(); });
document.addEventListener('click', event => { const m = marked(event); if (m) showTip(m); else hideTip(); });   //tap, on a phone

document$.subscribe(() => {
  hideTip();
  Promise.all([symbolsReady, mathReady]).then(() => {
    MathJax.startup.output.clearCache();
    MathJax.typesetClear();
    MathJax.texReset();
    MathJax.typesetPromise();
  });
});
