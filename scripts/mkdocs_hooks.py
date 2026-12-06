"""
MkDocs hooks for the site (mkdocs.yml: hooks), from the one table docs/javascripts/symbols.json:

  the glossary   each term's description is added to every page as an abbreviation (*[term]: text), so the term shows
                 it as hover text wherever it is used in running text
  the Symbols    the line <!-- symbols --> and <!-- terms --> on a page (docs/appendix-a/symbols.md) are replaced by
  page           tables of the symbols and of the terms

the hover text on symbols inside equations is from the same table, attached in the browser (docs/javascripts/mathjax.js)
"""
import json
import os

TABLE = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'docs', 'javascripts', 'symbols.json')


def tex(s):
  greek = {'Φ': '\\Phi', 'γ': '\\gamma', 'δ': '\\delta', 'η': '\\eta', 'ν': '\\nu', 'λ': '\\lambda', 'κ': '\\kappa',
           'ρ': '\\rho', 'τ': '\\tau', 'Ω': '\\Omega', 'ω': '\\omega'}
  body = greek.get(s['mi'], s['mi'])
  if s['bold']:
    body = '\\mathbf %s' % body
  if s['sub']:
    body += '_{%s}' % s['sub'] if len(s['sub']) == 1 else '_{\\text{%s}}' % s['sub'] if s['sub'].islower() else '_{%s}' % s['sub']
  return '$%s$' % body


def on_page_markdown(markdown, page, config, files):
  with open(TABLE) as f:
    table = json.load(f)
  if '<!-- symbols -->' in markdown:
    rows = ['| Symbol | Name | What it is |', '| --- | --- | --- |']
    for s in table['symbols']:
      other = ''.join(' ' + text.replace('On this page', 'On the page ' + where).replace('In step', 'On the page '
                      + where + ', in step') for where, text in s['on'].items())
      rows.append('| %s | %s | %s%s |' % (tex(s), s['name'], s['text'], other))
    markdown = markdown.replace('<!-- symbols -->', '\n'.join(rows))
  if '<!-- terms -->' in markdown:
    rows = ['| Term | What it means |', '| --- | --- |'] + ['| %s | %s |' % (t['term'], t['text']) for t in table['terms']]
    return markdown.replace('<!-- terms -->', '\n'.join(rows))        #no hover text on the glossary's own page
  return markdown + '\n\n' + '\n'.join('*[%s]: %s' % (t['term'], t['text']) for t in table['terms']) + '\n'


# the widths at which the theme folds its sidebars away. the theme (mkdocs-material 9.5.39) turns the navigation on
# the left into a slide-out drawer below 76.25em (1220px), and only below 60em (960px) drops the page's contents list
# on the right. the site wants the opposite order, so after the build the theme's stylesheet and script are rewritten
# to keep the navigation down to 60em, and docs/stylesheets/sidebars.css drops the contents list below 76.25em
WIDTHS = {
  os.path.join('assets', 'stylesheets'): ('main.', '.min.css', [('76.25em', '60em'), ('76.234375em', '59.984375em')]),
  os.path.join('assets', 'javascripts'): ('bundle.', '.min.js', [('(min-width: 1220px)', '(min-width: 960px)')]),
}


def on_post_build(config, **kwargs):
  for folder, (start, end, swaps) in WIDTHS.items():
    folder = os.path.join(config['site_dir'], folder)
    names = [n for n in os.listdir(folder) if n.startswith(start) and n.endswith(end)]
    for name in names:
      path = os.path.join(folder, name)
      with open(path, encoding='utf-8') as f:
        text = f.read()
      for old, new in swaps:
        if old not in text:
          print('WARNING -  mkdocs_hooks: %s has no "%s"; the theme may have changed, so the sidebars may fold in the old order' % (name, old))
        text = text.replace(old, new)
      with open(path, 'w', encoding='utf-8') as f:
        f.write(text)
    if not names:
      print('WARNING -  mkdocs_hooks: no %s*%s in the built site, so the sidebars fold in the theme\'s order' % (start, end))
