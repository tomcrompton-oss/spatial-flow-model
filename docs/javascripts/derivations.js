// Derivations: working that can be folded away, written as  ??? derivation "Title"  in a page (pymdownx.details).
// Each box opens and shuts on its own. A page that has any also gets a Show Derivations switch at the right of its title,
// in the page's corner (overrides/main.html), which opens or shuts them all and is remembered as the reader's choice
// for every page (localStorage), so a reader who always wants the working sees it open everywhere.

const DERIVATIONS_KEY = 'derivations';                   //'open' or 'shut'; nothing stored means shut

function derivationsOpen() {
  try { return localStorage.getItem(DERIVATIONS_KEY) === 'open'; } catch (e) { return false; }
}

function addDerivationSwitch() {
  const boxes = [...document.querySelectorAll('.md-typeset details.derivation')];
  if (!boxes.length || document.querySelector('.derivation-switch')) return;

  const toggle = document.createElement('button');
  toggle.type = 'button';
  toggle.className = 'derivation-switch';
  toggle.setAttribute('role', 'switch');
  toggle.title = 'Open or shut the working in boxes like the purple ones on this page. The choice is kept for every page.';
  const label = document.createElement('span');
  label.className = 'derivation-switch__label';
  label.textContent = 'Show Derivations';
  const track = document.createElement('span');
  track.className = 'derivation-switch__track';
  track.setAttribute('aria-hidden', 'true');
  toggle.append(label, track);

  const show = open => {
    toggle.setAttribute('aria-checked', String(open));
    boxes.forEach(box => { box.open = open; });
  };
  toggle.addEventListener('click', () => {
    const open = toggle.getAttribute('aria-checked') !== 'true';
    try { localStorage.setItem(DERIVATIONS_KEY, open ? 'open' : 'shut'); } catch (e) { /* private browsing: this page only */ }
    show(open);
  });

  let corner = document.querySelector('.md-typeset .page-corner');
  if (!corner) {                                         //a page without the corner: make one before the title
    corner = document.createElement('div');
    corner.className = 'page-corner';
    const title = document.querySelector('.md-content .md-typeset h1');
    (title || boxes[0]).before(corner);
  }
  corner.appendChild(toggle);
  show(derivationsOpen());
}

window.addEventListener('beforeprint', () => {
  document.querySelectorAll('.md-typeset details.derivation').forEach(box => { box.open = true; });
});

document$.subscribe(addDerivationSwitch);
