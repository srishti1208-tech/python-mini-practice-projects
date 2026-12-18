queue = [("srishti", "o re pya "), ("hena" ,"bin tere")]

def showqueue(queue):
    """Print everyone in the queue"""
    print()
    print(f"Current queue: ")
    print()
    for i,singer in enumerate(queue):
        name, song = singer
        print(f"{i+1}) {name} - {song}")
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
   
def next_singer(queue):
    name, song = queue.pop(0)
    print(f"NEXT UP: {name} - {song}")

def move_to_top(queue):
    name, song = queue.pop(0)
    print()
    position = int(input("Which position do you want to move to the top? "))
    queue.pop(position - 1)
    queue.insert(0,  (name, song))
    
    print(f"Moved {name} to the top of the queue!")


def remove_participation(queue):
    """Remove any singer"""
    name = input("Who do you want to remove? ").strip()
    print()
    for singer in queue:
        if singer[0] == name:
            queue.remove(singer)
            print(f"Removed {name} from the queue.")
        else:
            print("not found!!!")
           
     
    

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
        elif command == "next":
            next_singer(queue)
        elif command == "top":
            move_to_top(queue)
        elif command == "remove":
            remove_participation(queue)
        else:
            print("didn't got the right command") 

run_app(queue)
            
       

        