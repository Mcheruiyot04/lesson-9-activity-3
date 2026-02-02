print("select your ride")
print("1.bike")
print("2.car")

choice=int(input("enter your choice"))
if choice==1:
    print("what type of bike")
    bike_type=int(input("1.sports bike 2.cruiser bike"))
    if bike_type==1:
        print("you have selected sports bike")
    else:
        print("you have selected cruiser bike")
elif choice==2:
    print("what type of car")
    car_type=int(input("1.sedan 2.suv"))
    if car_type==1:
        print("you have selected sedan")
    else:
        print("you have selected suv")
        
else:
    print("wrong choice")