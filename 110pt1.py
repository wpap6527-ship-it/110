def total_amount(ba , perc):
    tip=(perc/100)*ba
    total = ba + tip
    total = round(total , 2)
    print(f"please pay{total}")
total_amount(140 , 50) 