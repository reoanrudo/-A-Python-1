# A-10: サイコロ
# dice()関数は1から6の整数をランダムに返す
# print(dice()) # 1から6の整数をランダムに出力する

import random


def dice():
    return random.randint(1, 6)
    # 別解その1
    # return random.choice(range(1, 7))
    # 別解その2
    # return random.randrange(1, 7, 1)


print(dice())
