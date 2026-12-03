# name: Timothy Oluwashijibomi Johnson
# student id: 101005643
# course: introduction to programming
# date: november 20th, 2026


# reference includes: al bhed substitution alphabet from assignment 2 pdf
ENGLISH = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz"
AL_BHED = "YPLTAVKREZGMSHUBXNCDIJFQOWypltavkrezgmshubxncdijfqow"


# reference: built using the pseudocode from the assignment PDF.
# i also looked up default parameters (key=1) on docs.python.org and used
# googleai to help figure out how to repeat the loop with the key.
def encode(message, key=1):
     # Repeated the cipher based on key value
    for count in range(key):
        result = ""
        for i in range(len(message)):
            found = False
            for j in range(len(ENGLISH)):
                if message[i] == ENGLISH[j]:
                    result += AL_BHED[j]
                    found = True
            if found == False:
                result += message[i]
        message = result
    return message


def decode(message, key=1):
    # reverses the process by looking up al bhed and swapping it into English
    for count in range(key):
        result = ""
        for i in range(len(message)):
            found = False
            for j in range(len(AL_BHED)):
                if message[i] == AL_BHED[j]:
                    result += ENGLISH[j]
                    found = True
            if found == False:
                result += message[i]
        message = result
    return message

# keep showing the menu to the user until they enter 3
choice = ""
while choice != "3":
    print("1. encode")
    print("2. decode")
    print("3. exit")
    choice = input("please choose between 1, 2, or 3: ")

    if choice == "1":
        text = input("please enter text to encode: ")
        print("Encoded:", encode(text))
    elif choice == "2":
        text = input("please enter text to decode: ")
        print("Decoded:", decode(text))
    elif choice == "3":
        print("Goodbye!")
    else:
        print("Invalid choice, try again.")




