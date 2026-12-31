"""Onde está o sol. Uso: sol.py <latitude> <AAAA-MM-DD> <HH:MM> [longitude fuso]
Sul e oeste são negativos. Sem longitude e fuso, a hora é a do sol (meio dia = sol no ponto mais alto);
com eles, é a do relógio. Exemplo: sol.py -23.55 2027-06-21 10:00 -46.63 -3
Mostra a altura acima do horizonte e a direção em graus, a partir do norte, no sentido do relógio.
"""
import sys, math, datetime as dt
if len(sys.argv) not in (4, 6): sys.exit(__doc__)
lat = math.radians(float(sys.argv[1])); d = dt.date.fromisoformat(sys.argv[2]); h, m = map(int, sys.argv[3].split(':')); hora = h + m / 60
g = 2 * math.pi / 365 * (d.timetuple().tm_yday - 1 + (hora - 12) / 24)
dec = .006918 - .399912*math.cos(g) + .070257*math.sin(g) - .006758*math.cos(2*g) + .000907*math.sin(2*g) - .002697*math.cos(3*g) + .00148*math.sin(3*g)
if len(sys.argv) == 6:
    eq = 229.18 * (.000075 + .001868*math.cos(g) - .032077*math.sin(g) - .014615*math.cos(2*g) - .040849*math.sin(2*g))
    hora += (eq + 4 * float(sys.argv[4]) - 60 * float(sys.argv[5])) / 60
H = math.radians(15 * (hora - 12))
alt = math.asin(math.sin(lat)*math.sin(dec) + math.cos(lat)*math.cos(dec)*math.cos(H))
az = math.degrees(math.atan2(-math.cos(dec)*math.sin(H), math.sin(dec)*math.cos(lat) - math.cos(dec)*math.sin(lat)*math.cos(H))) % 360
r = ['norte', 'nordeste', 'leste', 'sudeste', 'sul', 'sudoeste', 'oeste', 'noroeste'][round(az / 45) % 8]
print(f'altura {math.degrees(alt):.1f} graus, direção {az:.1f} graus ({r})' + (' : o sol está abaixo do horizonte' if alt <= 0 else ''))
