#!/usr/bin/env python3
"""Kit de torneio TomarPadel. Uso:

  python3 gerar.py <ficha> comeca-hoje [dia]
  python3 gerar.py <ficha> ao-vivo "Sábado · 5 Dezembro · 16:00"
  python3 gerar.py <ficha> classificacao <claro|azul> <post|story> "<rótulo>" "<subtítulo>"
  python3 gerar.py <ficha> classificacao-final <claro|azul> <post|story>
  python3 gerar.py <ficha> finais
  python3 gerar.py <ficha> campeoes ["Categoria=foto.jpg" ...]
  python3 gerar.py <ficha> barril-vencedor [foto.jpg]
  python3 gerar.py <ficha> galeria "Dia 2" "Sábado, 5 de dezembro" foto1.jpg foto2.jpg ...

<ficha> é o nome do ficheiro em config/ sem .json (ex.: natal-2026).
Os ficheiros saem em saida/<ficha>/.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import pecas as P

def main(a):
    if len(a) < 2: print(__doc__); return
    s, p, r = a[0], a[1], a[2:]
    if p == 'comeca-hoje': P.comeca_hoje(s, r[0] if r else None)
    elif p == 'ao-vivo': P.ao_vivo(s, r[0])
    elif p == 'classificacao': P.classificacao(s, r[0], r[1], r[2] if len(r) > 2 else '', r[3] if len(r) > 3 else '')
    elif p == 'classificacao-final': P.classificacao(s, r[0], r[1], '', 'final', final=True)
    elif p == 'finais': P.finais(s)
    elif p == 'campeoes': P.campeoes(s, dict(x.split('=', 1) for x in r))
    elif p == 'barril-vencedor': P.barril_vencedor(s, r[0] if r else None)
    elif p == 'galeria': P.galeria(s, r[2:], r[0], r[1], 'galeria-' + r[0].lower().replace(' ', '-'))
    else: print(__doc__)

if __name__ == '__main__': main(sys.argv[1:])
