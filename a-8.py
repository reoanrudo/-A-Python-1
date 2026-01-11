# A-8: リストを要素に持つリスト
# users_info を使って次のような出力をしてください
# Name: Bob, Age: 79
# Name: Tom, Age: 59
# Name: Ken, Age: 61

users_info = [["Bob", 79],
              ["Tom", 59],
              ["Ken", 61]]

for user in users_info:
    # 変数に置き換えたほうがprint文で見やすい
    name = user[0]
    age = user[1]

    print(f"Name: {name}, Age: {age}")

# 別解
# print('\n'.join([f"Name: {user_info[0]}, Age: {user_info[1]}" for user_info in users_info]))
