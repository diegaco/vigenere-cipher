#Vigenere cipher made by Diegaco

#settings
code = "helloworld" #any word you choose
table = "abcdefghijklmnopqrstuvwxyz" #max 26 chr and all letters of the alphabet must be in the table

#code
def selectmode():
	mode = int(input("Want to decrypt (1) or encrypt (2): "))
	
	if (mode == 1):
		decrypt()
	elif (mode == 2):
		encrypt()
	else:
		print("error")
		selectmode()

def encrypt():

	#preparing the word and code for encryption
	word = input("input the word: ") 
	code_encrypter = code
	word_lenth = len(word)
	code_lenth = len(code)
	final_world = ""

	#repeating the code to match the length of the word
	while (word_lenth > code_lenth):
		code_encrypter += code
		code_lenth = len(code_encrypter)

	#improving the word to make it easier to encrypt
	word = word.lower()
	word = word.replace(" ", "")

	#encripting the word
	for i, j in zip(word, code_encrypter):
		#getting the position of the letter in the table
		x = int(ord(i) - 96)
		y = (ord(j) - 96)

		#getting the letter in the table based on the position of the letter in the word and the position of the letter in the code
		table_line = (table[x-1:]) + table
		final_char = table_line[y-1]
		final_world += final_char

		

	print("final_world: ", final_world)

	action = input("Close the program (1) or restart (2): ") 
	if (action == "1"):
		exit()
	elif (action == "2"):
		selectmode()
	else:
		print("error")
		selectmode()


def decrypt():

	#preparing the word and code for decryption
	word = input("input the word: ") 
	code_encrypter = code
	word_lenth = len(word)
	code_lenth = len(code)
	final_world = ""

	#repeating the code to match the length of the word
	while (word_lenth > code_lenth):
		code_encrypter += code
		code_lenth = len(code_encrypter)

	#decrypting the word
	for j, i in zip(word, code_encrypter):

		#getting the position of the letter of code in the table
		x = int(ord(i) - 96)

		#getting the position of the letter of the word in the table in the line of the letter of the code
		table_line = (table[x-1:]) + table
		y_pos_in_line = 0
		for k in table_line:
			if (k != j):
				y_pos_in_line += 1
			else:
				break

		#getting the letter in the table based on the position of the letter in the code and the position of the letter in the line of the code
		final_char = table[y_pos_in_line]
		final_world += final_char

	print("final_world: ", final_world)

	action = input("Close the program (1) or restart (2): ") 
	if (action == "1"):
		exit()
	elif (action == "2"):
		selectmode()
	else:
		print("error")
		selectmode()

#initializing the program
selectmode()

#hii :)
