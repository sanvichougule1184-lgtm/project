import os
import shutil
import time

files=[]
filesize=[]
docs=[".pdf",".doc",".docx",".txt",".pptx"]
videos=[".mp4",".wmv"]
audio=[".mp3",".wav"]
images=[".jpeg",".png",".gif",".bmp"]
names=["images","video","audio","docs"]
dir_path=[]
ext=[]
tempcr=[]
ind1=[]
folder=[]
count=[]
def crfolder():
     i=0
     c1=0
     print("called cr folder")
     print(dir_path)
     print(folder)
     while i<len(folder):
         d1=os.path.join(dir_path[0],folder[i])
         c1=c1+1
         #print(str)
         print(d1)
         os.mkdir(d1)
         i=i+1
     count.insert(0,c1)   
      

def movefile():
     #images=0,videos=1,audio=2,docs=3
     i=0
     while i<len(ext):
          if (ind1[i]==0):
               source_file=dir_path[0]
               destination_file=os.path.join(dir_path[0],names[0])
               s1_file=os.path.join(source_file,files[i])
               file_size=os.path.getsize(source_file)
               filesize.insert(i,file_size)
               print(filesize[i])
               os.makedirs(destination_file,exist_ok=True)
               shutil.move(s1_file,destination_file)
               print(f"File '{s1_file}' moved successfully to '{destination_file}'")
          elif(ind1[i]==1):
               source_file=dir_path[0]
               destination_file=os.path.join(dir_path[0],names[1])
               s1_file=os.path.join(source_file,files[i])
               os.makedirs(destination_file,exist_ok=True)
               shutil.move(s1_file,destination_file)
               print(f"File '{s1_file}' moved successfully to '{destination_file}'")
          elif(ind1[i]==2):
               source_file=dir_path[0]
               destination_file=os.path.join(dir_path[0],names[2])
               s1_file=os.path.join(source_file,files[i])
               os.makedirs(destination_file,exist_ok=True)
               shutil.move(s1_file,destination_file)
               print(f"File '{s1_file}' moved successfully to '{destination_file}'")
          elif(ind1[i]==3):
               source_file=dir_path[0]
               destination_file=os.path.join(dir_path[0],names[3])
               s1_file=os.path.join(source_file,files[i])
               os.makedirs(destination_file,exist_ok=True)
               shutil.move(s1_file,destination_file)
               print(f"File '{s1_file}' moved successfully to '{destination_file}'")
          
          i=i+1
        

def stat(temp,temp1,temp2,temp3):
     #temp=images,temp1=video,temp2=audio,temp3=docs
     total=temp+temp1+temp2+temp3
     print(total)
     print("Files by cateogry:") 
     print("Images:",temp)
     print("video:",temp1)
     print("audio:",temp2)
     print("Documents:",temp3)
     print("folders created:",count)
     print("Total files processed:",total)
     
def scanfolder():
    i=0
    j=0
    temp=0
    temp1=0
    temp2=0
    temp3=0
    flag=0
    while i<len(files):
          x=files[i]
          root,extension=os.path.splitext(x)
          ext.insert(i,extension)
          i=i+1
    print(ext)
    t1=set(ext)
    tempcr=list(t1)
    print(f"Unique element of list:,{tempcr}")
   
    i=0
    flag=0
    while i<len(ext):
       j=0
       flag=0
       while j<len(images):
        if (ext[i]==images[j]):
                    temp=temp+1
                    str="images"
                    flag=1
                    ind1.insert(i,0)
                    if (temp==1):
                         folder.insert(i,"images")
                         print(folder[i])
                    break
                  
        else:
                 j=j+1
     
       if (flag!=1):
          flag=0
          j=0
          while j<len(videos):
              if (ext[i]==videos[j]):
                  temp1=temp1+1
                  str="videos" 
                  flag=1
                  ind1.insert(i,1)
                  if (temp1==1):
                       folder.insert(i,"videos")
                  break
              else:
                    j=j+1  

       if (flag!=1):
             flag=0
             j=0
             while j<len(audio):
                   if (ext[i]==audio[j]):
                         
                         temp2=temp2+1
                         str="audio"
                         flag=1
                         ind1.insert(i,2)
                         if(temp2==1):
                              folder.insert(i,"audio")
                         
                         break
                   else:
                         j=j+1
       
       if (flag!=1):
             flag=0
             j=0
             while j<len(docs):
                   #print(docs[j])
                   if (ext[i]==docs[j]):
                         #print(" ",ext[i]," ",docs[j])
                         temp3=temp3+1
                         str="docs"
                         flag=1
                         ind1.insert(i,3)
                         if(temp3==1):
                              folder.insert(i,"docs")
                         
                         break
                   else:
                         j=j+1

       i=i+1         

    print("---------")
    print(ind1)
    print(folder) 
    crfolder()
    movefile()
    stat(temp,temp1,temp2,temp3)
    
    

def main():
    #cimages.insert(0,0)
    #cdocs.insert(0,0)
    #cvideos.insert(0,0)
    #caudio.insert(0,0)
    folder_path=input("Please enter folder path:")
    print(f"you entered: {folder_path}")
 
    if os.path.exists(folder_path) and os.path.isdir(folder_path):
   
       scan_files_listdir(folder_path)
       dir_path.insert(0,folder_path)
       """directory="./x1"        
       all_files=scan_files_listdir(directory) 
       print(f"files in '{directory}':{all_files}")"""
       print(files)
       
       scanfolder()
      

       print("The path is valid directory")
    else:
        print("The path is not valid directory or does not exist")    

    
def scan_files_listdir(directory_path):
    
    print(f"directory_path:{directory_path}")
    for entry in os.listdir(directory_path):
        full_path=os.path.join(directory_path,entry)
        if os.path.isfile(full_path):
            files.append(entry)
    return files
    

    
if __name__ == "__main__":
         start_time=time.time()
         print(start_time)
         main()
         end_time=time.time()
         print(end_time)
         elapsed_time=end_time-start_time
         print(f"Execution time:{elapsed_time:.4f} seconds")