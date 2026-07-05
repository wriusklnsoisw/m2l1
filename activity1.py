medical = input('do you have a medical condition (write Y or N)').lower()

if medical == 'y':
    print('allowed')
else:
    attendance = int(input('type your attendance'))
    if attendance > 75:
        print('allowed')
    else:
        print('not allowed')

