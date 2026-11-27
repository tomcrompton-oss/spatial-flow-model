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
