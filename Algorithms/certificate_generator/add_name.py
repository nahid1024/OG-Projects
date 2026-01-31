name=input("What name do you want to display? ")

read=open("names.txt",'r')
found=f"{read.read()}\n{name}"

write= open("names.txt",'w')
write.write(found)
write.close()

