with open("Fruits","r+") as p1:
    p1.read()
    p1.write("\nMango")

with open("Fruits","r") as p2, open("Modified","w") as p3:
   content=p2.read()
   

   p3.write(content)
   
   


 

try:#Here I am putting the code that might give and error.
   file_name=input("Enter the file name:")
   with open(file_name,"r") as p1:
     content= p1.read()
     print(content)
   

except FileNotFoundError:#Here I am giving the error that may be shown and how to handle it.
     print("You tried your best but file name is not found")

   