f = open("file.txt","r")               #Open the file in read mode 
text = f.read()                        # Read its contents 
print(text)
f.close()                              # close file




fi = open("file2.txt","r")
data = fi.read()
print(data)
fi.close()