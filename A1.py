def HotelBill(Amount,tip_per):
    t = Amount*(tip_per*0.01) + Amount
    print(f"Please pay, ${t}")
HotelBill(150,20)