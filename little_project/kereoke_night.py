queue = [("srishti ", "riya "), ("hena " ,"priya ")]

def showqueue(queue):
    """Print everyone in the queue"""
    print()
    print(f"Current queue: ")
    print()
    for singer in queue:
        name, song = singer
        print(f"{name} - {song}")
    print()
    print("Do you wnat to quit or add or remove ???")

def prompt_for_singer():
    name = input("Name: ").strip().title()
    song = input("Song: ").strip().title()
    return name, song



# def add_participation():
#     print("Enter thr participant which you want to add")
#     participant=input("> ")
#     queue.append(participant)
def add_participation(queue):
    """Ask for the participant to be added"""
    name, song = prompt_for_singer()
    print(name, song)
    queue.append((name, song))
    print(f"Added {name} to the queue")
   

def remove_participation(queue):
    """Remove any singer"""
    print("[Remove any singer]")

# def remove_participation():
#     print("Remove any participant you want to remove")
#     item = input("> ").strip()
#     if item in queue:
#         queue.remove(item)
#         print(f"Removed: {item}")
#     else:
#         print("Participant not found in queue.")
   

def run_app(queue):
    print("="* 40 )
    print("WELCOME!!!!")
    print("="* 40)

    is_running = True

    while is_running:
        showqueue(queue)
        
        command = input("> ")
        
        
        if command == "quit":
            is_running = False
            print("BYEEEE!!!!")
        elif command == "add":
            add_participation(queue)
        elif command == "remove":
            remove_participation(queue)
        else:
            print("didn't got the right command")

run_app(queue)
            
       

        