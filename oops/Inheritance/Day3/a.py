
# # multiple-inheriatnce
# # hierachial -inheriatance 

# # multiple-inheratnce :-- mult p , but one child

# # hi :-- one pa --> mult childs

# class srinu:
#     def __init__(self):
#         self.height="170cm"
#         print(self.height,"12th line")
        
#     def height(self):
#         print(self.height,"is srinu height","15th line")


# class anjali:
#     def __init__(self):
#         self.intel="VerySmart"
#     def thinking(self):
#         print(self.intel,"thinking")
    
# class vamsi(srinu,anjali):
#     def __init__(self):
#         srinu.__init__(self)
#         srinu.height(self)
#         anjali.__init__(self)
#         anjali.thinking(self)
        
# vamsi() 
# youtube example:-

class user:
    def __init__(self):
        pass
    
    def login(self,cn):
        print(cn,"loggedin successfully.....")
    
    def watch_videos(self,vr):
        print("you are watching ",vr)
    

class uploader:
    def __init__(self):
        pass
    
    def upload_video(self,u_video):
        print("you uploaded ", u_video)
    
class contentCreator(user,uploader):
    def __init__(self,chnlName,ref_video_cnl,upl_vid):
        user.login(self,chnlName) 
        user.watch_videos(self,ref_video_cnl)
        uploader.upload_video(self,upl_vid)
     
     
abc=contentCreator("vamsi_cookings","village_cooking_chnl","biryani withe eggs&chicken")   
# abc.watch_videos("village_cooking_cnl")

    






    
# # ambiquity    