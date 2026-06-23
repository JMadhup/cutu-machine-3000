import network
import socket
from center_test import OLED_1inch54

o = OLED_1inch54()
o.fill(o.black)
o.show()
# --- Your functions ---
def on_yes():
    print("Yes pressed!")
    # e.g. update OLED, toggle GPIO, etc.

def on_no():
    print("No pressed!")
    # e.g. update OLED, toggle GPIO, etc.
    
def on_next():
    o.start = True
    print("Next pressed!")
    
def on_open():
    o.blink_text("Press 'NEXT'")

# --- Read your HTML file ---
with open('index.html', 'r') as f:
    html = f.read()

# --- Wi-Fi setup ---
wlan = network.WLAN(network.STA_IF)
wlan.active(True)
wlan.connect('AIC CO-WORKING-1', 'AIC@2026')
while not wlan.isconnected():
    print("wating for connection")
#print('IP:', wlan.ifconfig()[0])
ip = wlan.ifconfig()[0]
s="Enter the following IP address: "+str(ip)
o.write_center(s)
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
        print("Next pressed!")
        conn.send('HTTP/1.1 200 OK\r\n\r\nOK')

    elif path == '/' or path == '/index.html':
    # Ignore browser prefetch/speculative requests
        if 'Purpose: prefetch' in request or 'Sec-Purpose: prefetch' in request:
            conn.send('HTTP/1.1 204 No Content\r\n\r\n')
        else:
            conn.send('HTTP/1.1 200 OK\r\nContent-Type: text/html\r\n\r\n' + html)
            on_open()

    conn.close()