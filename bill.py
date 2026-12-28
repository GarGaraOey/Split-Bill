import os
from split import splitBill

def main():
  print("Split Bill System")
  print("1. Equality Split \n2. Indiviudal Split \n3. Proporsional Split \n")
  print("Choose You\'re Split Mode")

  mode = input(": ")
  splitting = splitBill(mode)
  print(splitting)

def stop():
  ulang = input("Mau Ulang? (Let/Space) : ").strip()
  if not ulang:
    print("Thanks For Use")
    return False
  else:
    os.system('clear')
    return True

if __name__ == "__main__":
  play = True
  while play:
    main()
    play = stop()
    
    