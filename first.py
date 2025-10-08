import math
places = []
places.append('Tartu')
places.append('Tallinn')
places.append('lambilinn')
places[1:1] = ['Ülemiste','Pärnus']

places.append('Rapla')
places[3:3] = ['Rapla']
print(places)

linn = places.index('Pärnus')
linn_nimi = places[linn]

mitu = int(math.ceil((len(places[linn])/2-1)))
print(linn_nimi[mitu].upper())