summa = float(input("Xarid summasi: "))

if summa >= 100000:
    yetkazish = 0
else:
    yetkazish = summa * 0.10

yakuniy = summa + yetkazish
print("Yetkazib berish:", yetkazish)
print("Yakuniy to‘lov:", yakuniy)
