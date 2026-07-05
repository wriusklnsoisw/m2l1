option1 = input('select your ride: bike or car').lower()

if option1 == 'bike':
    bikeoption = input('do you want scooty or scooter bike?').lower()
    if bikeoption == 'scooty':
        print('you have chosen the scooty bike')
    else:
        print('you have chosen the scooter bike')
else:
    caroption = input('do you want fasty or speedy car?').lower()
    if caroption == 'fasty':
        print('you have chosen fasty car')
    else:
        print('you have chosen speedy car')
 