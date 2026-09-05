class student():
    def __init__(self, name):
        self.name = name
        
        
s1 = student("Ali")   #here Ali is attributes
print(s1.name)
del s1.name #for delete attribute
print(s1.name)