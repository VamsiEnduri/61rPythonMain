# # # # # # inheritance :-- 
# # # # # # oops :--
# # # # # # inheritance :--  code resuability, modularity

# # # # # inheritance :-- 
# # # # # parent nunchi child ki charctesitics vastayi

# # # # # father :-- voice base :-- boy --> base voice , smile :-- boy smile 
# # # # # mother :-- skin tone :-- child skin tone, mother intelligent :-- child 


# # # # # parent :-- child :-- parent behaviour, 

# # # # # parent class :-- varibles (body parts), methods (beh) :-- child :-- access chesukogaltdi

# # # # inehritance :-- oka class lo unna varibles, methods, manaki vero classes again rayalasi vastundi

# # # class admin:
# # #     def __init__(self,userName,userPhNum):
# # #         self.un=userName
# # #         self.up=userPhNum

# # #     def showDetails(self):
# # #         print(self.un,self.up)   

# # # obj1=admin("admin123","9876543210")
# # # obj1.showDetails()

# # # # DRY :-- donot repeat yourself
# # # class driver:
# # #     def __init__(self,userName,userPhNum):
# # #         self.un=userName
# # #         self.up=userPhNum

# # #     def showDetails(self):
# # #         print(self.un,self.up)   

# # # obj1=driver("driver123","9876543210")
# # # obj1.showDetails()


# # # class customer:
# # #     def __init__(self,userName,userPhNum):
# # #         self.un=userName
# # #         self.up=userPhNum

# # #     def showDetails(self):
# # #         print(self.un,self.up)   

# # # obj1=customer("customer123","9876543210")
# # # obj1.showDetails()

        

# # # class userSwiggy:
# # #     def __init__(self):
# # #         pass

# # #     def showDetails(self):
# # #         pass

# # class srinu:
# #     surName="Enduri" #cls varible
# #     def __init__(self,name,role,loc): # def cons method
# #         self.n=name 
# #         self.r =role
# #         self.l= loc

# #     def showWorkingDetails(self): # define method
# #         print(f"{self.n} is working as {self.r} in {self.l}")

# # # obj1=srinu("srinu","daily labour","ap")
# # # obj1.showWorkingDetails()
      
# # class vamsi(srinu): # child class
# #     pass

# # obj1=vamsi("vamsi","trainer","hyd")
# # # print(obj1)
# # print(obj1.surName,"surname")
# # obj1.showWorkingDetails()
# # # obj1.showWorkingDetails()
# # class a:
# #     def __init__(self):
# #         print(" a class")
# # a()
# class mother:
#     color="white"
#     height=5.3
#     name="anjali"
#     skinTone="white"
#     surname="enduri"
#     def __init__(self,name,height,skinTone):
#         self.n=name 
#         self.h=height
#         self.s=skinTone
#         print(f"{self.n} and {self.h} and {self.s}","instance print statement")
#     def showDetails(self):
#         print(f"{self.n} and {self.h} and {self.s}")
        
# class child(mother):
#     # pass
#     def __init__(self,n,h,s):
#         print("chidl class")
#         print(super().surname)
#         super().__init__(n,h,s)
#         super().showDetails()
# obj1=child("ravi",5.5,"white")


class userSwiggy:
    platform="Swiggy" # cls varible
    def __init__(self,customer_name,customer_ordered_food_item):
        self.cn=customer_name #ins var
        self.ofi=customer_ordered_food_item #inst var
        print(self.cn,self.ofi)

    def showDetails(self): # defined method
        print("10000coders") 


class customer(userSwiggy):
    # platform="Siggy"
    def __init__(self,cname,orderredItem):
        super().__init__(cname,orderredItem) #calling # vamsi biryani
        print(super().platform) # swiggy
        super().showDetails() #10000coders

    def showDetails()    

customer("vamsi","biryani")    


# data ni child class nunchi parent class __init__() loki pampichhav

# i ahve accessed parent attributes (vars) and parent properties (methids) in child class with the help of super