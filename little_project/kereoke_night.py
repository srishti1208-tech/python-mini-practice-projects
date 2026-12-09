queue = [("srishti ", "riya "), ("hena " ,"priya ")]

def showqueue(queue):
    """Print everyone in the queue"""
    print("[the queue goes here]")





def run_app(queue):
    print("="* 40 )
    print("WELCOME!!!!")
    print("="* 40)

    is_running = True

    while is_running:
        showqueue(queue)
        print()
        command = input("Do you wnat to quit or add or remove ???")
        if command == "quit":
            is_running = False
            print("BYEEEE!!!!")

run_app(queue)
            
       

        