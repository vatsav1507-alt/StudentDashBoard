with open("emp.txt", "w") as f:
    f.writelines(["I am working as an Assistant professor"
                  "I am from Vijayawada\n"])

with open("emp.txt", "r") as f:
    data = f.read()
    print(data)
