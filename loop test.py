import time
#from math import ceil
SCK  =  10
MOSI =  11
RST  =  12
CS   =  13
DC   =  14

class OLED_1inch54():
    
    def __init__(self):
        
        self.width = 128
        self.height = 64
                
    def single_line(self,s,y=27):
        
        for i in range(len(s)):
            x_pos = 63-i*4
            time.sleep(0.01)
        return x_pos

    def multi_line(self,s):
        
        s=s.split()
        l=""
        l1=[]
        for i in range(len(s)):
            l+=s[i]
            l+=" "
            
            if(len(l)+(len(s[i+1]) if i+1<len(s) else 0)>16):
                l=l[:-1]
                l1.append(l)
                l=""
                
            elif i==len(s)-1:
                l=l[:-1]
                l1.append(l)
            
        if len(l1) % 2 == 1:
            #self.multi_line_write_odd(l1)
            y_center = 27
        else:
            y_center = 31
            
        y_val=len(l1)//2
        for i in range(len(l)):
            x=self.single_line(l1[i],y_center-(8*(y_val-i)))
        
            
    def write_center(self,s):
        
        s=str(s)
        
        if len(s) < 17:
            self.single_line(s)
        
        elif len(s) > 128:
            print("String too long")
            
        else:
            self.multi_line(s)
            
            
    def blink_text(self,s):
        
        s=str(s)
        
        while True:
            self.text(s,0,2,self.white)
            self.show()
            time.sleep(0.4)
            self.text(s,0,2,self.black)
            self.show()
            time.sleep(0.4)
            
        
o = OLED_1inch54()

o.write_center("Would you still like him if he was a worm?")
