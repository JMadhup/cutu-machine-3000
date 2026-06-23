with open("cat.png","rb") as cat:
    f = cat.read()
    b = bytearray(f)
    
print(f)