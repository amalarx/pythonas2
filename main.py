driver_name = input("Enter driver name: ")
distance = float(input("Enter distance: "))
destination = str(input("Enter destination: "))
consumption = float(input("Enter fuel consumption: "))
price = float(input("Enter fuel price: "))

litres_needed = distance*consumption/100
fuel_cost=litres_needed*price

if distance<100:
    category = "Short trip"
elif distance >=100 and distance<500:
    category = "Medium trip"
else:
    category = "Long trip"

print("="*30)
print("Driver: ",driver_name)
print("Distance: ",distance)
print("Destination: ",destination.upper())
print( "Fuel cost",fuel_cost)
print("Category: ", category)

print("="*30)
print("Cost breakdown:")
for i in range(100,int(distance)+1,100):
    litres = i * consumption / 100
    costsofar = litres * price
    print(i, "km ->",costsofar)

print("="*30)
print("Destination uppercase:", destination.upper())
print("Destination lowercase:", destination.lower())
print("Length:",len(destination))
print("Letter 'a' count :", destination.lower().count("a"))
print("="*30)






