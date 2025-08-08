import re

def main():
   
    text = "If we find peace in our 1ifes do we find its \f meaning or the 1ack of it?\n"
    result= re.search("no", text)
    alls= re.findall("i", text)
    repeat =0
    for every in alls:
        repeat+= 1
        print (repeat)
    
    print("There are no matches" if result is None else result)
    print("There are no matches" if alls is None else alls)
    print("\n \n")

    print(re.findall(r"\d", text))
    print(re.findall(r"\f", text))
    print(re.findall(r"\s", text))
    print(re.findall(r"\w", text))

if __name__ == "__main__":
    main()
