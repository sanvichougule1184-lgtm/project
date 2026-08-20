import getpass
import time

name=[]#different account name
pin=[]#corresponding pin
uid=[]#userid
balance=[]#each user balance
balance.insert(0,10000)
balance.insert(1,5000)
dep=[]#to record deposit
transferamount=[]#to record transfer amount
withdrawamount=[]#to record withdraw amount
qramount=[]#to record money transfer by qr code
number=[]
inde=[]#deposit index
intfm=[]#transfer money
inwidraw=[]#withdraw money
inqramount=[]#qramount 
decoded_string=[]#list of qr code string
trpayee=[]#list of payee recorded through transfer money
payee=[]#list of payee recorded through qr code
inpayee=[]#index for payee

qrtimestamp=[]#qrt imestamp
detimestamp=[]#deposit timestamp
witimestamp=[]#withdraw timestamp
trtimestamp=[]#transfer timestamp
trcategory=[]#transfer money cateogary
minimum=[]
payeerank=[]
delpayeerank=[]
duptransferamount=[]
indtop=[]


def reg():
    count=0

    while count<2:
          u1=int(input("enter your user ID:"))
          n1=input("enter your name:")
          p1=getpass.getpass("enter your 4 digit pin:")
          if len(p1)!=4 or not p1.isdigit():
                print("invalid pin ")
          else:    
                uid.insert(count,u1)
                pin.insert(count,p1)
                name.insert(count,n1)
          count=count+1
def report_category_spend(count):
    i=0
    cat=input("Enter the category:")
    while i<len(transferamount):
        x=trcategory[i]
        if x==cat:
           ind=i
           print(transferamount[i],"Rs.transfered from userid:",uid[count],"to userid: ",trpayee[i],"at time",trtimestamp[i],"under category:",trcategory[i])
           print("\n")
           i=i+1
        else:
           i=i+1
def report_top_payees():
     i=0
     while i<len(transferamount):
          x=transferamount[i]
          duptransferamount.insert(i,x)
          i=i+1
     
     i=0
     k=0
     c=0
     duptransferamount.sort(reverse=True)
     #print(duptransferamount)
     while i<len(duptransferamount):
         a=duptransferamount[i]
         k=0
         while k<len(transferamount):
            b=transferamount[k]
            if a==b:
               indtop.insert(c,k)
               c=c+1
            k=k+1
         i=i+1     
     unelement=list(dict.fromkeys(indtop))
     #print(unelement)
     print("Top Payee Ranking:")
     i=0
     while i<len(unelement):
        x=unelement[i]
        print("User ID:",trpayee[x],"Amount transfered:",transferamount[x])
        i=i+1

           
def transaction(count):
     ldep=len(dep)
     i=0
     while i<ldep:
         print("amount deposited =",dep[i],"Rs. deposited at account of userid ",uid[count],"at time",detimestamp[i])  
         i=i+1  
     tamountlength =len(transferamount)
     i=0
     while i<tamountlength:
          print("amount transfer=",transferamount[i],"Rs. transfered from userid",uid[count],"to account with userid",trpayee[i],"at time",trtimestamp[i],"under the category",trcategory[i])
          i=i+1
     twdamountlength =len(withdrawamount)
     i=0
     while i<twdamountlength:
          print("amount withdraw=",withdrawamount[i],"Rs. withdrawn from account of userid",uid[count],"at time",witimestamp[i])
          i=i+1  
     tqramount=len(qramount)
     i=0        
     while i<tqramount:
          print("amount paid by qr is:",qramount[i],"to",payee[i],"at time",qrtimestamp[i])
          i=i+1


def qr_pay(decoded_string,count):
    ts=time.time()
    u2=int(input("enter the amount to be paid:"))
    print("amount",u2,"paid to",decoded_string,"from account with user name",name[count])
    x=inqramount[0]
    
    qramount.insert(x,u2)
    payee.insert(x,decoded_string)  
    qrtimestamp.insert(x,time.ctime(ts))  
    balance[count]=int(balance[count])-u2
    print("balance amount:",balance[count]) 
   


    
def qr_tran(count):
     import cv2

     def decode_qr_code(image_path):
        img = cv2.imread(image_path)

        if img is None:
            print(f"Error: Could not read image from {image_path}")
            return None
        
        detector = cv2.QRCodeDetector()
        decoded_text, points, straight_qrcode = detector.detectAndDecode(img)

        return decoded_text

    # Example usage:
     qr_code_image_path = "C:/Users/Dell/Desktop/pythontraining/api_hub/s1.png"  # Replace with your image path
     decoded_string = decode_qr_code(qr_code_image_path)
     
     if decoded_string:
        print(f"Decoded QR code: {decoded_string}")
        qr_pay(decoded_string,count)
            
     else:
        print("No QR code found or could not be decoded.")        


     
        
                   
                    
def transfermoney(count):
          ts=time.time()

          account=int(input("enter user id to which you want to transfer amount:"))
          amount=int(input("enter amount of money you want to transfer:"))
    
          category=input("Enter the category:")
          if balance[count] >1000:  
             balance[count]=int(balance[count])-amount
             #print(balance[count])
     
             print("Rs.",amount,"transfered to account with user id ",account)
     
             x=intfm[0]
     
             trpayee.insert(x,account)   
             trcategory.insert(x,category)
             transferamount.insert(x,amount)
             trtimestamp.insert(x,time.ctime(ts))
             intfm[0]=intfm[0]+1
          else:
             print("Not possible to transfer amount due to insufficient amount")   
     
                 
def deposit(count):
     ts=time.time()
     amount=int(input("enter amount to be deposited:"))
     print("amount deposited: ",amount,"Rs. deposited in account of user id=",uid[count])  
     balance[count]=int(balance[count])+amount
     print("balance in account:",balance[count],"Rs.")
     
     x=inde[0]
     dep.insert(x,amount)
     detimestamp.insert(x,time.ctime(ts)) 
     inde[0]=inde[0]+1
     
def withdraw(count):
     ts=time.time()
     amount=int(input("enter amount to be withdrawn:" ))
     print("Rs.",amount,"withdrawn from account having user id",uid[count])
     balance[count]=int(balance[count])-amount
     print("balance amount=",balance[count],"Rs.")
     x=inwidraw[0]
     withdrawamount.insert(x,amount)
     witimestamp.insert(x,time.ctime(ts))
     
def usermenu(balance,count):
    
    while True:
      print("\n1.Check Balance\n2.Deposit\n3.withdraw\n4.transfer money\n5.transaction history\n6.qr_tran\n7.top_payee\n8.report category spend\n9.Logout ")
      print("--------------------")
      choice=input("chose an option:   ")
      if choice=="1":
         print("balance amount :",balance[count])      
      elif choice=="2":
              deposit(count)
              
      elif choice=="3":
            withdraw(count)
            
      elif choice=="4":
            x=intfm[0]
            transfermoney(count)
      elif choice=="5":
            transaction(count)
      elif choice=="6":
           qr_tran(count)
      elif choice=="7":
            report_top_payees()
      elif choice=="8":
           report_category_spend(count)
      elif choice=="9":
          print("Logged out successfully")
          break
            
 
def login():
    u1=int(input("enter your user ID:"))  
    
    i=0
    while i<3:   
            p1=getpass.getpass("enter your 4 digit pin:")
            if len(p1)!=4 or not p1.isdigit() :
               print("invalid pin ") 
               i=i+1
               continue
            else:
        
               lenpin=len(pin)
               count=0
        
               while count<lenpin:
                  
                  if u1==uid[count]:
                
                     if p1==pin[count]:
                        print("--------------------")
                        print("hello",name[count])
                        print("--------------------")
                        usermenu(balance,count)
                     else:
                         print("--------------------")
                         print("pin and user id does not match")
                         
                         break
                  count=count+1   
            break      
    if i==3:
        print("You have entered wrong pin 3 times ")

def qr_generate():
    import pyqrcode
    import png
    qr=pyqrcode.create("Hello")
    qr.png('s2.png',scale=10)
    qr=pyqrcode.create("hello abcd")
    qr.png('s3.png',scale=10) 
    qr=pyqrcode.create("abcd123")
    qr.png('s4.png',scale=10)


def main():
    
    inde.insert(0,0)
    intfm.insert(0,0)
    inwidraw.insert(0,0)
    inqramount.insert(0,0)
    minimum.insert(0,0)
    qr_generate()
    
    while True:
        print("********************")
        print("1.Register")
        print("2.Login")
        print("3.Exit")
        print("********************")
        choice=input("choose an option:  ")
        if choice=="1":
            reg() 
        elif choice=="2":
             login()
        elif choice=="3":     
              print("--------------------")
              print("exit the application")
              print("--------------------")
              break
        else:
             print("invalid choice")         

if __name__ == "__main__":
    main()