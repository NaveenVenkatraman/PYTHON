fileHandle = open("Input.txt","r")
writeModelFile = open("Output.txt","w")

try:
    line = fileHandle.read()
    print(line)
    
    writeModelFile.write(line)
    
except FileNotFoundError:
    print("The File Name is not exists")
except:
    print("Exception")
finally:
    print("Complete the Exection")
    fileHandle.close()
    writeModelFile.close()