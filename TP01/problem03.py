#Temperature Converter
def celsius_to_fahrenheit(c, round_to=1):
  F = (c*9/5+32)
  return round(F, round_to)
def fahrenheit_to_celsius(f, round_to=1):
  C = (f - 32)*5/9
  return round(C, round_to)

#(a) Use a for loop with range(0, 101, 20) to print the

print(" °C  |    °F") 
print("-----+-------")
for c in range (0, 101, 20):
  f = celsius_to_fahrenheit(c)
  print(f"{c:3}  |  {f:6.1f}")

#(b) convert 98.6F to Celsius
c= fahrenheit_to_celsius(98.6)
print(f"\n98.6 F = {c} C")

#(c) convert 37 C to Fahrenheit and back
f= celsius_to_fahrenheit(37)
c= fahrenheit_to_celsius(f)
print(f"37 C = {f} F")
print(f"{f} F = {c} C")

#(d) Round to 3 decimal places
print(celsius_to_fahrenheit(37.123, round_to=3))

# The default argument is useful here because it allows us to use a function easily without recalling a value every time.