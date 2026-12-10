#!/bin/sh
# Priprema stranice za objavu na Cloudflareu.
# Kopira gotov pregled (dizajn/futur/out s grane dizajna) u mapu site/,
# a početnu stranicu (varijanta-3.html) sprema i kao index.html.
# Pokretanje iz korijena repoa:  sh objava/pripremi.sh [grana-dizajna]
set -e
GRANA="${1:-origin/claude/project-thread-dkskl7}"
git fetch -q origin "${GRANA#origin/}"
rm -rf site && mkdir site
git archive "$GRANA" dizajn/futur/out | tar -x --strip-components=3 -C site
# ne objavljuju se: stare varijante, uvodni pregled i pomoćne datoteke
rm -f site/varijanta-1.html site/varijanta-2.html site/pregled.html site/kuca3d/exp.html
rm -rf site/kuca3d/_t
cp site/varijanta-3.html site/index.html
cp objava/_headers objava/robots.txt site/
python3 objava/obrasci.py site
python3 objava/dovrsi.py site
echo "site/ spreman: $(find site -type f | wc -l) datoteka, $(du -sh site | cut -f1)"
