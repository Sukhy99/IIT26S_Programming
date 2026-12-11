def readFile(Filename: str) -> str:
    Filehandler = open(Filename, "r", encoding = "utf-8")
    content = ""
    Row = Filehandler.readline()
    while Row != "":
        content += Row
        Row = Filehandler.readline()
    Filehandler.close()
    return content

def main():
    print("Program starting.")
    print("This program can read a file.")
    Filename = input("Insert filename: ")
    fileContent = readFile(Filename)
    print(f"#### START {Filename} ####")
    print(fileContent)
    print(f"#### END {Filename} ####")
    print("\nProgram ending.")
    return None
main()