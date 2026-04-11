tasks = []
def getInput():
    print("Введите команду")
    return input()

def parse(prompt):
    processed = prompt.split(" ")
    match processed [0]:
        case "list":
            return handleCommand("list")
        case "remove":
            return handleCommand(processed [0], processed [1])
        case _:
            return handleCommand("add", prompt)

def handleCommand(command:str, argument:str=None)->None:
    if command == "list":
        for index in range(len(tasks)):
            task = tasks[index]
            print(f"{index} {task}")
    
    if command == "remove":
        indexToRemove = int(argument)
        tasks.pop(indexToRemove)
    
    if command == "add":
        tasks.append(argument)
        print("таск добавлен")

def main():
    while True:
        prompt = getInput()
        parse(prompt)

if __name__ == "__main__":
    main()