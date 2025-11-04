temperature = int(input("오늘의 온도는 몇 도인가요? "))

if temperature >= 30:
    print("너무 더워요! 🥵")
elif temperature >= 20:
    print("날씨가 좋아요 ☀️")
elif temperature >= 10:
    print("조금 쌀쌀하네요 🍂")
else:
    print("추워요! 🥶")
