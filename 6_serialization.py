from pydantic import BaseModel

class Address(BaseModel):

    city: str
    state: str
    pin: str

class Patient(BaseModel):

    name: str
    gender: str = 'Male'
    age: int
    address: Address

address_dict = {'city': 'gurgaon', 'state': 'haryana', 'pin': '122001'}

address1 = Address(**address_dict)

patient_dict = {'name': 'nitish', 'age': 35, 'address': address1}

patient1 = Patient(**patient_dict)

# By default, model_dump() returns all fields, including those with default values
# You can customize this behavior using parameters like include, exclude, and exclude_unset
# exclude_unset=True will exclude fields that were not explicitly set (i.e., fields with default values)
# model_dump() returns a dictionary representation of the model
temp = patient1.model_dump(exclude_unset=True)

print(temp) # {'name': 'nitish', 'age': 35, 'address': Address(city='gurgaon', state='haryana', pin='122001')}
print(type(temp)) # <class 'dict'>