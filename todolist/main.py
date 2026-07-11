tasks  = []

def parseDatabase ():
    global tasks
    with open("database","r", encoding="utf-8") as file:
            tasks = file.read().splitlines()

def writeInFile():
    global tasks
    with open("database","w", encoding="utf-8") as file:
        file.seek(0)
        for index in range(len(tasks)):
            task = tasks[index]
            file.write (task + "\n")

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
        case "scratch":
            return handleCommand(processed [0], processed [1])
        case "s ":
            return handleCommand("error")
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
        writeInFile()

    if command == "add":
        tasks.append(argument)
        writeInFile()

    if command == "scratch":
        indexToScratch = int(argument)
        print(indexToScratch)
        task = tasks[indexToScratch]
        print(task)
        tasks[indexToScratch] = f"s {task}"
        print(task)
        writeInFile()

    if command == "error":
        print("error")
    


def main(): 
    while True:
        parseDatabase()
        prompt = getInput()
        parse(prompt)
if __name__ == "__main__":
    main()
