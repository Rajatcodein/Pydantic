
def inserted_patient(name:str,age: int):
    if type(name)==str and type(age)==int:
        if age >0:

            print(name)
            print(age)
            print(" inserted detail Successfully ")
        else:
           raise ValueError('Age should be positive')
    else:
        raise TypeError('Data should be correct data type')
    

def updated_patient(name:str,age: int):
    if type(name)==str and type(age)==int:
        if age >0:

            print(name)
            print(age)
            print(" inserted detail Successfully ")
        else:
           raise ValueError('Age should be positive')
    else:
        raise TypeError('Data should be correct data type')

inserted_patient('Rajat',-75)

