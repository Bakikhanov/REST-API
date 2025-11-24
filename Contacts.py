contacts = {
    "Anar": "050 280 68 33",
    "Ibrahim": "055 644 89 90",
    "Haci": "070 693 31 23"
}

Kim = input( 'kimin nomresini axtarirsiniz: ')

if Kim in contacts:
    print( contacts[Kim] )
else:
    print('Bele bir nomre yoxdur')
