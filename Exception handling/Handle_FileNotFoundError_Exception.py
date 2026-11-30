try:
    file = open('sample.txt','r')
    content = file.read

    print("file content")
    print(content)

    file.close
except FileNotFoundError:
    print(f"error: the file is not exist.")