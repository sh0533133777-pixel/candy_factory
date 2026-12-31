number = int(input("enter how many candy ?: "))
if number <= 0:
    print("ERROR")
    exit()
elif number > 100000:
    print("it is too big")

membership = input("are you a member? yes/no: ")
delivery_express = input("do you want exspres delivory? yes/no: ")

big_packs = number // 48
remain = number % 48
mid_packs = remain // 12
remain = remain % 12
small_packs = remain // 4
single_candy = remain % 4

print("big packs:", big_packs)
print("medium packs:", mid_packs)
print("small packs:", small_packs)
print("singal candy:", single_candy)


weight_big = big_packs *800
weight_mid = mid_packs *220
weight_small = small_packs *80
weight_single = single_candy *18
total_weight = weight_big +mid_packs +small_packs +single_candy

KG = total_weight // 1000
GR = total_weight % 1000

if GR <= 5000:
    vehicle = "ekectric_bicycle"
elif:
    if GR <= 20000:
        vehicle = "mothorcycle"
    else:
        vehicle = "van"
#print("vehicle:", vehicle)

price_big = big_packs *120
price_mid = mid_packs *35
price_small = small_packs *14
price_single = single_candy *4
total_price = price_big +mid_packs +small_packs +single_candy

if big_packs >=3:
    total_price = total_price *0.90
if membership == "yes" and total_price > 200:
    total_price = total_price -15

exspress_ship = 50
ship_cost = 25
if total_price >=300:
    ship_cost = 0    
if vehicle == "van":
    exspress_ship = 90

if delivery_express == "yes" and single_candy >= 0:
    print("warrning single unit might melt")


    



















