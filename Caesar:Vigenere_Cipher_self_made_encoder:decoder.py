alphabet = 'abcdefghijklmnopqrstuvwxyz'

# Caesar Cipher Encoder 
def caesar_encode(message, offset):
    encoded_message = ''  #empty string to store the encoded message
    for character in message.lower(): #loop through each character in the message
        if character in alphabet:
            character_index = alphabet.find(character)
            encoded_message += alphabet[(character_index + offset) % 26] #shift character by offset and wrap around using modulo
        else:
            encoded_message += character
    return encoded_message

# Caesar Cipher Decoder
def caesar_decode(message, offset):
    decoded_message = ''
    for character in message.lower(): 
        if character in alphabet:
            character_index = alphabet.find(character) #find the index of the character in the alphabet
            decoded_message += alphabet[(character_index - offset) % 26] #shift character back by offset and wrap around using modulo
        else:
            decoded_message += character
    return decoded_message

bruteforce_message = "vhfinmxkl atox kxgwxkxw tee hy maxlx hew vbiaxkl hulhexmx. px'ee atox mh kxteer lmxi ni hnk ztfx by px ptgm mh dxxi hnk fxlltzxl ltyx."

# Brute Force Caesar Decoder
def brute_force_caesar(bruteforce_message):
    for offset in range(1, 26): #try all possible offsets from 1 to 25
        decoded = caesar_decode(bruteforce_message, offset)
        print(f"Offset {offset} :{decoded}") #print the offset and the decoded message

# Vigenere Cipher Decoder 
def vigenere_decode(message, keyword):
    keyword_phrase= '' #empty string to store the repeated keyword phrase
    keyword_index = 0
    message =message.lower() #convert message to lowercase
    for character in message.lower(): #loop through each character in the messsage and repeat in character of keyword throughout the message
        if keyword_index >= len(keyword):
            keyword_index = 0
        if character in alphabet: 
            keyword_phrase += keyword[keyword_index]
            keyword_index += 1
        else:
            keyword_phrase += character

    decoded_message = ''
    #loop through each character in the message and decode it using the corresponding character in the keyword phrase
    for i in range(len(message)):
        if message[i] in alphabet:
            original_character_index = alphabet.find(message[i])
            keyword_character_index = alphabet.find(keyword_phrase[i])
            decoded_character_index = (original_character_index + keyword_character_index) % 26
            decoded_message += alphabet[decoded_character_index]
        else:
            decoded_message += message[i]
    return decoded_message

print(vigenere_decode("txm srom vkda gl lzlgzr qpdb? fepb ejac! ubr imn tapludwy mhfbz cza ruxzal wg zztcgcexxch!", "friends"))

# Vigenere Cipher Encoder - Does the opposite of the decoder
def vigenere_encode(message, keyword):
    keyword_phrase= ''
    keyword_index = 0
    message = message.lower()
    for character in message:
        if keyword_index >= len(keyword):
            keyword_index = 0
        if character in alphabet:
            keyword_phrase += keyword[keyword_index]
            keyword_index += 1
        else:
            keyword_phrase += character

    encoded_message = ''
    for i in range(len(message)):
        if message[i] in alphabet:
            original_character_index = alphabet.find(message[i])
            keyword_character_index = alphabet.find(keyword_phrase[i])
            encoded_character_index = (original_character_index - keyword_character_index) % 26
            encoded_message += alphabet[encoded_character_index]
        else:
            encoded_message += message[i]
    return encoded_message
#Had to use some help from AI assistant to figure out the Vigenere cipher, but I understand how it works now.