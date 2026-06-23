import network
import socket

# --- Your functions ---
def on_yes():
    print("Yes pressed!")
    # e.g. update OLED, toggle GPIO, etc.

def on_no():
    print("No pressed!")
    # e.g. update OLED, toggle GPIO, etc.
    
def on_next():
    print("Next pressed!")

# --- Read your HTML file ---
with open('index.html', 'r') as f:
    html = f.read()

# --- Wi-Fi setup ---
wlan = network.WLAN(network.STA_IF)
wlan.active(True)
wlan.connect('AIC CO-WORKING-1', 'AIC@2026')
while not wlan.isconnected():
    print("wating for connection")
print('IP:', wlan.ifconfig()[0])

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

    else:
        # Serve the main page
        conn.send('HTTP/1.1 200 OK\r\nContent-Type: text/html\r\n\r\n' + html)

    conn.close()