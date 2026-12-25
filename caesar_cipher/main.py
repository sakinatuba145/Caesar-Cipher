from art import logo
print(logo)

alphabet = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']

def caesar(original_text, shift_number, encode_or_decode):
    cipher_text = ""
    if encode_or_decode == "encode":
        shift_number *= -1
    for char in original_text:
        if char not in alphabet:
            cipher_text += char
        else:
            shifted_position = alphabet.index(char) + shift_number
            shifted_position = shifted_position % len(alphabet)
            cipher_text += alphabet[shifted_position]
    print(f"Here is the encoded result: {cipher_text}")

should_continue = True
while should_continue:
    direction = input("Type 'encode' to encrypt, type 'decode' to decrypt:\n")
    text = input("Type your message:\n").lower()
    shift = int(input("Type the shift number: \n"))
    caesar(text, shift, direction)
    restart = input("Type 'yes' if you want to go again. Otherwise, type 'no':\n" )
    if restart == "no":
        should_continue = False
        print("Goodbye!")






