from machine import Pin, SPI
import framebuf
import time
import network
import socket

SCK  =  10
MOSI =  11
RST  =  12
CS   =  13
DC   =  14
SSID = "Juneja"
PWD = "home@4321"

q = ["Haaave you met Madhup?","Do you think he is cute?","Do you like his company?",
             "Do you like-like him?","Would you still like him if he was a worm?",
             "Do you want to go on a date-date with him?"]

n1 = ["Didn't know you were this forgetful", "Let me remind you", "Madhup is the guy who has been a lot on your mind lately","Now try again"]
n2 = ["Oh,so you think he is extremely handsome", "Great"]
n3 = ["Oh, so you LOVE his company", "Great"]
n4 = ["Liar! Liar! Cutu pants on fire!","Try to be a little more true to yourself this time"]
n5 = ["Heartless!","Try again with a little more feeling"]
n6 = ["Resistance is futile!"]

y = [1,1,1,1,"Awwwww","Text him the following password","Tere bina lagda na dil adiye, karke bahana koi mil adiye"]

class OLED_1inch54(framebuf.FrameBuffer):
    
    def __init__(self):
        
        self.width = 128
        self.height = 64
        self.white = 0xffff
        self.black = 0x0000
        
        self.cs = Pin(CS, Pin.OUT)
        self.rst = Pin(RST, Pin.OUT)
        self.dc = Pin(DC, Pin.OUT)
        
        self.spi = SPI(1,10000_000,polarity=0, phase=0,sck=Pin(SCK),mosi=Pin(MOSI),miso=None)
        self.dc(1)
        self.buffer = bytearray(self.height * self.width // 8)
        super().__init__(self.buffer, self.width, self.height, framebuf.MONO_VLSB)
        self.init_display()
        
    def write_cmd(self, cmd):
        self.cs(1)
        self.dc(0)
        self.cs(0)
        self.spi.write(bytearray([cmd]))
        self.cs(1)

    def write_data(self, buf):
        self.cs(1)
        self.dc(1)
        self.cs(0)
        self.spi.write(bytearray([buf]))
        self.cs(1)

    def init_display(self):
        """Initialize dispaly"""  
        self.rst(1)
        time.sleep(0.001)
        self.rst(0)
        time.sleep(0.01)
        self.rst(1)
        
        self.write_cmd(0xAE)# Turn off the display

        self.write_cmd(0x00)# Set low column address
        self.write_cmd(0x10)# Set high column address
    
        self.write_cmd(0x20)# Set memory addressing mode
        self.write_cmd(0x00)# Horizontal addressing mode
        
        self.write_cmd(0xC8)# Set COM scan direction
        self.write_cmd(0xA6)# Set normal/inverse display
        
        self.write_cmd(0xA8)# Set multiplex ratio
        self.write_cmd(0x3F)# Set ratio to 63
        
        self.write_cmd(0xD3)# Set display offset
        self.write_cmd(0x00)# Offset value is 0
    
        self.write_cmd(0xD5)# Set display clock divide ratio/oscillator frequency
        self.write_cmd(0x80)# Default divide ratio
    
        self.write_cmd(0xD9)# Set pre-charge period
        self.write_cmd(0x22)# Default value
    
        self.write_cmd(0xDA)# Set COM pin configuration
        self.write_cmd(0x12)# Default configuration
    
        self.write_cmd(0xDB)# Set VCOMH
        self.write_cmd(0x40)# Default value
        
        self.write_cmd(0xA1)# Set segment remap
        self.write_cmd(0xAF)# Turn on the display

    def show(self):
        for page in range(0,8):
            self.write_cmd(0xb0 + page)
            self.write_cmd(0x04)
            self.write_cmd(0x00)
            self.dc(1)
            for num in range(0,128):
                self.write_data(self.buffer[page*128+num])
                
    def single_line(self,s,y=27):
        
        for i in range(len(s)):
            x_pos = 59-i*4
            self.fill_rect(0,y,128,8,self.black)
            self.text(s[:i+1],x_pos,y,self.white)
            self.show()
            time.sleep(0.01)
    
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
        for i in range(len(l1)):
            self.single_line(l1[i],y_center-(8*(y_val-i)))
        
            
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
            self.text(s,16,31,self.white)
            self.show()
            time.sleep(0.4)
            self.text(s,16,31,self.black)
            self.show()
            time.sleep(0.4)
            
o = OLED_1inch54()

def on_yes():
    print("Yes pressed!")
    
def on_no():
    print("No pressed!")
    
def on_next():
    print("Next pressed!")
    
def on_first_next():
    global s
    o.fill(o.black)
    print("Next pressed!")
    o.show()
    o.write_center("Welcome to cutu-machine 3000")
    while True:
        conn, addr = s.accept()
        request = conn.recv(1024).decode()
    
    # Extract the path from the HTTP request
        path = request.split(' ')[1] if ' ' in request else '/'
        if path == '/yes':
            on_yes()
            conn.send('HTTP/1.1 200 OK\r\n\r\nOK')
            
        elif path == '/no':
            on_no()
            conn.send('HTTP/1.1 200 OK\r\n\r\nOK')
        
        elif path == '/next':
            on_next()
            conn.send('HTTP/1.1 200 OK\r\n\r\nOK')
            
        conn.close()
            
def on_start():
    o.fill(o.black)
    o.write_center("Welcome to cutu-machine 3000")
    time.sleep(1)
    o.fill(o.black)
    o.write_center("Press 'NEXT' to continue")

# --- Read your HTML file ---
with open('index.html', 'r') as f:
    html = f.read()

wlan = network.WLAN(network.STA_IF)
wlan.active(True)
wlan.connect(SSID,PWD)
while not wlan.isconnected():
    print("wating for connection")
ip = wlan.ifconfig()[0]
text="Enter the following IP address: "+str(ip)
o.write_center(text)
o.show()

# --- Web server ---
addr = socket.getaddrinfo('0.0.0.0', 80)[0][-1]
s = socket.socket()
s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
s.bind(addr)
s.listen(5)

while True:
    conn, addr = s.accept()
    request = conn.recv(1024).decode()
    
    # Extract the path from the HTTP request
    path = request.split(' ')[1] if ' ' in request else '/'

    if path == '/yes':
        on_yes()
        conn.send('HTTP/1.1 200 OK\r\n\r\nOK')

    elif path == '/no':
        on_no()
        conn.send('HTTP/1.1 200 OK\r\n\r\nOK')
        
    elif path == '/next':
        on_first_next()
        conn.send('HTTP/1.1 200 OK\r\n\r\nOK')

    elif path == '/' or path == '/index.html':
    # Ignore browser prefetch/speculative requests
        if 'Purpose: prefetch' in request or 'Sec-Purpose: prefetch' in request:
            conn.send('HTTP/1.1 204 No Content\r\n\r\n')
        else:
            conn.send('HTTP/1.1 200 OK\r\nContent-Type: text/html\r\n\r\n' + html)
            on_start()

    conn.close()

o.write_center("Nahi ho paega")

#o.show()
