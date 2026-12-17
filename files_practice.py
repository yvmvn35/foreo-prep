# write a file
with open("products.txt", "w", encoding="utf-8") as file:
    file.write("LUNA\n")
    file.write("BEAR\n")
    file.write("UFO\n")

# read it back 
with open("products.txt", "r", encoding="utf-8") as file:
    content = file.read()
    print(content)
    print(content.splitlines())

#with open("products.txt", "r", encoding="utf-8") as file:
    #    for line in file:
     #   print("Product:", line.strip())