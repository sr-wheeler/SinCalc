import casioplot
import math
print("\n\n\n\n\n     Welcome to\nSinusoid 1.2 Alpha\n   CASIO   Edition")
unimportant = input("\n\nPress Enter\nto continue.")
if unimportant != "":
  print("\n\n\n\n\n\n\n\n\n\n\n\n\nERROR\nTry again later!")
else:
  a = input("\n\n\n\n\n\n\n\n\namplitude\n:::")
  b = input("period\n:::")
  c = input("phase shift\n:::")
  d = input("mean\n:::")
  a = float(a)
  b = float(b)
  c = float(c)
  d = float(d)
  va = input("What do you need?\n1 max/min\n2 solve for an x\n3 solve for a y\n4 exit\n5 Future Updates\n>")
  if va == "1":
    ma = d + a
    mi = d - a
    ma = str(ma)
    mi = str(mi)
    print("max: " + ma + "\nmin: " + mi)
  if va == "2":
    y = input("What is the y?\n>>")
    y = float(y)
    cero = (y - d)
    uno = (cero/a)
    dos = math.asin(uno)
    tres = (b * dos)
    cuatro = (tres / (2 * math.pi))
    cinco = (cuatro + c)
    cinco = str(cinco)
    print(cinco)
  if va == "3":
    x = input("What is the x?\n>>")
    x = float(x)
    uno = (x - c)
    dos = ((2 * math.pi) * uno)
    tres = math.sin(dos)
    cuatro = (a * tres)
    cinco = (cuatro + d)
    cinco = float(cinco)
    print(cinco)
  if va == "4":
    print("Wow thanks.")
  if va == "5":
    print("Upcoming features\nNone planned")
  if va == "67":
    print("Do it yourself.")
  elif va != "1" and va != "2" and va != "3" and va != "4" and va != "5" and va != "67":
    print("ERROR\nplease try again\nlater!")
