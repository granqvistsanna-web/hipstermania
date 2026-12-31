from pathlib import Path
p=Path(__file__).parent
for src in ('manus','manus-Emma1'):
    s=(p.parent/(src+'.txt')).read_text()
    i=s.index('EMMA (med örat')
    j=s.index('ORDNINGSVAKT\n',i)
    s=s[:i]+'''EMMA (med örat mot dörren)

Jag hör ingenting. Det är helt tyst.

Kortet viker sig. Ingrid får ögonkontakt med Emma.

INGRID (lågt, bestämt)

Okej. Vi sparkar in den. På tre.

Emma nickar. De backar två steg. Kön makas åt sidan.

INGRID

Ett…

Emma håller undan burkarna. Båda tar sats, vända mot dörren.

INGRID

Två…

De lyfter varsitt knä. Innan Ingrid hinner säga tre kliver en ORDNINGSVAKT (45, trött) in i korridoren.

'''+s[j:]
    (p/(src+'-nedrakning.txt')).write_text(s)
