import json

""" for understanding the json.loads() method, 
    we will take a string and convert it into a dictionary  """
d = '{"name": "John", "age": 30, "city": "New York"}'
print(type(d))  # output --> <class 'str'>

data = json.loads(d)
print(data["name"])  # output --> John
print(type(data))  # output --> <class 'dict'>


""""same json.dumps() method is used to convert a dictionary into a string"""

# example 1

person_dict = {"name": "John", "age": 30, "city": "New York"}
person_json = json.dumps(person_dict)
print()
print(type(person_json))  # output --> <class 'str'>
print(person_json)  # output --> {"name": "John", "age": 30, "city": "New York"}
