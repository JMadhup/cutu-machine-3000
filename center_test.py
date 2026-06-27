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
#SSID = "Juneja"
#PWD = "home@4321"

NETWORKS = [("Airtel_TheDunphyHousehold","12345678"),("Juneja","home@4321")]

q = ["Haaave you met Madhup?","Do you think he is cute?","Do you like his company?",
             "Do you like-like him?","Would you still like him if he was a worm?",
             "Do you want to go on a date-date with him?"]

n1 = ["Didn't know you were this forgetful", "Let me remind you", "Madhup is the guy who has been a lot on your mind lately","Now try again"]
n2 = ["Oh,so you think he is extremely handsome", "Great"]
n3 = ["Oh, so you LOVE his company", "Great"]
n4 = ["Liar! Liar! Cutu pants on fire!","Try to be a little more true to yourself this time"]
n5 = ["Heartless!","Try again with a little more feeling"]
n6 = ["Resistance is futile!","Try again!"]

y = [1,1,1,1,5,6]
y5 = ["Awwwww","He would also still like you if you were a worm"]
y6 = ["Yayayay","You will not regret this!","Text him the following password:","I was starting to think you would never ask. Ofcourse I will go out with you, dumbass"]
step = 0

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
            y_center = 27
        else:
            y_center = 31
            
        y_val=len(l1)//2
        for i in range(len(l1)):
            self.single_line(l1[i],y_center-(8*(y_val-i)))
        
            
    def write_center(self,s):
        
        self.fill(self.black)
        self.show()
        
        s=str(s)
        
        if len(s) < 17:
            self.single_line(s)
        
        elif len(s) > 128:
            print("String too long")
            
        else:
            self.multi_line(s)
            
            
    def blink_text(self,s):
        
        self.fill(self.black)
        self.show()
        
        s=str(s)
        
        while True:
            self.text(s,30,31,self.white)
            self.show()
            time.sleep(0.4)
            self.text(s,30,31,self.black)
            self.show()
            time.sleep(0.4)
            
    def show_heart(self):
    
        self.fill(self.black)
    
    # 11x10 pixel heart, centered at (64, 32)
        heart_pixels = [
            (1,0),(2,0),(4,0),(5,0),
            (0,1),(3,1),(6,1),
            (0,2),(6,2),
            (0,3),(6,3),
            (1,4),(5,4),
            (2,5),(4,5),
            (3,6)
        ]
    
        ox, oy = 58, 27   # top-left origin to center the heart
        for px, py in heart_pixels:
            self.pixel(ox + px, oy + py, self.white)
    
        self.show()
        time.sleep(2)
    
o = OLED_1inch54()
    
def on_yes():
    global step,y
    if step == 6:
        o.blink_text("GAME OVER!")
    if y[step]==1:
        step+=1
        o.show_heart()
        o.write_center(q[step])
    elif y[step]==5:
        o.show_heart()
        for i in y5:
            o.write_center(i)
            time.sleep(1.5)
        step+=1   
        o.write_center(q[step])
    elif y[step]==6:
        o.show_heart()
        for i in y6:
            o.write_center(i)
            time.sleep(1.5)
        step+=1
         
def on_no():
    global step,n1,n2,n3,n4,n5,n6,q
    if step == 0:
        for i in n1:
            o.write_center(i)
            time.sleep(1.5)
        o.write_center(q[step])
    elif step == 1:
        for i in n2:
            o.write_center(i)
            time.sleep(1.5)
        step+=1
        o.write_center(q[step])
    elif step == 2:
        for i in n3:
            o.write_center(i)
            time.sleep(1.5)
        step+=1
        o.write_center(q[step])
    elif step == 3:
        for i in n4:
            o.write_center(i)
            time.sleep(1.5)
        o.write_center(q[step])
    elif step == 4:
        for i in n5:
            o.write_center(i)
            time.sleep(1.5)
        o.write_center(q[step])
    elif step == 5:
        for i in n6:
            o.write_center(i)
            time.sleep(1.5)
        o.write_center(q[step])
    
def on_first_next():

    o.fill(o.black)
    o.show()
    o.write_center(q[step])
    while True:
        conn, addr = s.accept()
        request = conn.recv(1024).decode()
        path = request.split(' ')[1] if ' ' in request else '/'
        
        if path == '/yes':
            on_yes()
            conn.send('HTTP/1.1 200 OK\r\n\r\nOK')
            
        elif path == '/no':
            on_no()
            conn.send('HTTP/1.1 200 OK\r\n\r\nOK')
        
        elif path == '/next':
            conn.send('HTTP/1.1 200 OK\r\n\r\nOK')
            if step == 6:
                o.blink_text("GAME OVER!")
            else:
                pass
            
        conn.close()
            
def on_start():
    o.fill(o.black)
    o.write_center("Welcome to the cutu-machine 3000")
    time.sleep(1)
    o.fill(o.black)
    o.write_center("Press 'NEXT' to start the game")

# --- Read your HTML file ---
with open('index.html', 'r') as f:
    html = f.read()

wlan = network.WLAN(network.STA_IF)
wlan.active(True)
connected = False

for ssid,pwd in NETWORKS:
    o.write_center("Connecting to network...")
    wlan.connect(ssid,pwd)
    
    for _ in range(20):
        if wlan.isconnected():
            break
        time.sleep(0.5)
        
    if wlan.isconnected():
        connected = True
        break
    else:
        wlan.disconnect()
        time.sleep(1)
        
if connected:
    ip = wlan.ifconfig()[0]
    text="Enter the following IP address: "+str(ip)
    o.write_center(text)
    
if not connected:
    o.blink_text("Not in range")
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
    path = request.split(' ')[1] if ' ' in request else '/'

    if path == '/next':
        conn.send('HTTP/1.1 200 OK\r\n\r\nOK')
        conn.close()
        on_first_next()
        

    elif path == '/' or path == '/index.html':
    # Ignore browser prefetch/speculative requests
        if 'Purpose: prefetch' in request or 'Sec-Purpose: prefetch' in request:
            conn.send('HTTP/1.1 204 No Content\r\n\r\n')
        else:
            conn.send('HTTP/1.1 200 OK\r\nContent-Type: text/html\r\n\r\n' + html)
            on_start()

    conn.close()
