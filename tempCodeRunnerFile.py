with open("Fruits","r+") as p1:
    p1.read()
    p1.write("\nMango")

with open("Fruits","r") as p2, open("Modified","w") as p3:
   content=p2.read()
   

   p3.write(content)