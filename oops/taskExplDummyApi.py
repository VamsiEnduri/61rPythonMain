import requests

apiURL="https://dummyjson.com/products"

response=requests.get(apiURL)
print(response,"res")
# User #1 → Leanne Graham (Sincere@april.biz)

class jsonApiUser:
    def __init__(self,id,title,price,stock):
        self.i=id 
        self.t=title 
        self.p=price 
        self.s=stock 
    def showDetails(self):
        # pass
        # : Laptop (₹50000) – Stock: 12
        print(f"{self.t} ( {self.p} ) -Stock:  {self.s}")  

    def buyProduct(self,item,qty,id):
        # print(qty,"qty")
    #    if item == self.t:
    #     if qty > self.s:
    #         print(f"{item} is out of stock , we are having only {self.s} but you are quoting for {qty}")
    #     else:
    #         print(f"{item} is in stock , we are preaparing your order ")  


        if self.i <=3:
            if 1==id:
                if qty <self.s:
                    print(f" im buying {qty} products in product with {self.i} id","a")
            elif 2 ==id:
                print(f" im buying {qty} products in product with {self.i} id","b")
            else:
                print(f" im buying {qty} products in product with {self.i} id","c")       
        
wantedItem=input("enter ur product like icecream,chilli powder etc..")
wantedQty=int(input("entr no of items you want to purchcase :-- ike 1 r 20 etc.."))
itemId=int(input("enetr id :-- "))

if response.status_code == 200:
    data=response.json()
    # print(type(data))
    mainData=data["products"]
    print(type(mainData))
    for i in mainData :
        id_i=i["id"]
        title_i=i["title"]
        price_i=i["price"]
        stock_i=i["stock"]
        obj1=jsonApiUser(id_i,title_i,price_i,stock_i)
        # obj1.showUser()
        # obj1.showDetails()
        obj1.buyProduct(wantedItem,wantedQty,itemId)


  
