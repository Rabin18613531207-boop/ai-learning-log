gacha = ['play','原神','鸣潮','明日方舟',]
#gacha = [原神]
#gacha = [鸣潮]
#gacha = [明日方舟]
match gacha:
    case ['play']:
        print('玩啥？')
    case ['play', game1, *games]:
        print('小伙爱玩' + game1 + 'and' .join(games))
    case ['原神']:
        print('原批')
    case ['鸣潮']:
        print('潮批')
    case ['明日方舟']:
        print('舟批')
print('game1='+game1)
print('games=',games)