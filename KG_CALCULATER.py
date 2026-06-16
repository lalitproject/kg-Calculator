a = int(input("enter kg you know\n 1 for 1kg\n 2 for half kg\n 3 for mukkaa\n 4 for quater : "))
if a == 1:
	aa=int(input("1kg rate : "))
	ab=aa/2
	print(f"{ab} is half kg rate")
	ac=ab/2
	print(f"{ac} is quater kg rate")
	ad=ab+ac
	print(f"{ad} is mukkaa kg rate")
if a == 2:
	aa=int(input("enter half kg rate : "))
	ab=aa+aa
	print(f"{ab} is 1 kg rate")
	ac=aa/2
	print(ac,"is quater kg rate")
	ad=aa+ac
	print(f"{ad} is mukkaa kg rate")
if a==3:
	aa=int(input("enter mukka kg rate : "))
	ac=aa/3
	ab=aa+ac
	print(f"{ab} is 1 kg rate")
	print(f"{ac} is quater kg")	
	ad=ab/2
	print(f"{ad} is half kg rate")
if a==4:
	aa=int(input("enter quater kg rate : "))	
	ab=aa+aa
	ac=ab+aa
	ad=ab+ab
	print(f"{ab} is half kg rate")
	print(f"{ac} is mukka kg rate")
	print(f"{ad} is 1 kg rate")
	