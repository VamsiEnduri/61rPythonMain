import requests

apiURL=" https://jsonplaceholder.typicode.com/users"

response=requests.get(apiURL)
print(response,"res")
# User #1 → Leanne Graham (Sincere@april.biz)

class jsonApiUser:
    def __init__(self,id,name,email):
        self.i=id 
        self.n=name 
        self.e=email 
    def showUser(self):
        # pass
        print(f"User #{self.i} -> {self.n} ({self.e})")  

    def getEmailDomain(self):
        splittableEmail=self.e 
        splittableEmailOutput=splittableEmail.split("@")
        print(splittableEmailOutput,"output")
        print(splittableEmailOutput[1])
        # print(splittableEmail,"se")
        # print(self.e)


if response.status_code == 200:
    data=response.json()
    for i in data :
        id_i=i["id"]
        name_i=i["name"]
        email_i=i["email"]
        obj1=jsonApiUser(id_i,name_i,email_i)
        # obj1.showUser()
        obj1.getEmailDomain()


  
