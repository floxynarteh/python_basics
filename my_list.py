beverages = [ ]
while True: 
    print('Enter the name of beverages you have in the shop' + str(len(beverages) + 1) + '(Or enter nothing to stop.) :')
    name = input()
    beverages.append(name)
    if name == '':
        break
#beverages = beverages + [name]
print('The list of beverages are:')
for name in beverages:
    print(' ' + name)
        
