#isimlar=['Ali', 'Vali', 'Abror']
#print('salom', isimlar.pop(0), 'bugun yugurishga boramizmi \n',isimlar.pop(1),'sen ham borasanmi')



sonlar=[6, -8, 20, -2, 44]


sonlar.append("gavar")#oxirina qosh
sonlar.insert(0, 9)#birinchi duradi
sonlar.remove(44)#44 ochadi
del sonlar[1]#-8 ochadi
print(sonlar)




t_shaxslar=['Dostayeviskiy']
z_shaxslar=['abror']
t_shaxslar.pop()
z_shaxslar.pop()
print('men tarixiy')


dost=[]
dost.append('ali')
dost.append('ermak')
dost.insert(0, 'gavar')
dost.append('sanji')
dost.append(32)
print(dost)
dost.remove('sanji')
dost.remove(32)
print(dost)



mehmon=[]
mehmon.append(dost.pop(0))
mehmon.append(dost.pop(-1))
print(f"{mehmon}lar keldi")




sonlar=list(range(100,200,2))
print(sonlar)


cars = ['bmw','mercedes benz', 'volvo', 'general motors', 'tesla', 'audi']
print(cars[0:2])
print(cars[2:5])
print(cars[:1])


sonlar = [1, 2, 3, 4, 5]
sonlar1=sonlar[:]
sonlar1.append(6)
sonlar1.append(7)
print(sonlar[1:3])
print(sonlar)
print(sonlar1)




trac=('volvo', 'mers', 'man','daf')
trac=list(trac)
trac.append('kamaz')
trac.insert(0,78)
trac[1]='gavar'
trac=tuple(trac)
print(trac)



number=list(range(120,1200,2))
print(number)
print(sum(number))
print(max(number)-min(number))
print(len(number))
print(number[:21])
print(number[-21:])
orta=len(number)//2
print(number[orta-10:orta+10])