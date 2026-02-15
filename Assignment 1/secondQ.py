#Q2: Temperature of a city in Fahrenheit degrees is input through the keyboard. Write a
#program to convert this temperature into Centigrade degrees.##
f = float(input("Enter the city temp in  fahrenheit : "))
temp = (f-32)*5/9
print("The city temp in celsius is %f ", temp)
