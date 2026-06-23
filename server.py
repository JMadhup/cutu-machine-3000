import network
import socket
from time import sleep
import machine
import rp2
import sys
from picozero import pico_led

ssid = "AIC CO-WORKING-1"
pwd = "AIC@2026"

def connect():
    
    wlan = network.WLAN(network.STA_IF)
    wlan.active(True)
    wlan.connect(ssid,pwd)
    while wlan.isconnected() == False:
        print("Waiting for connection..")
        sleep(1)
    ip = wlan.ifconfig()[0]
    print(f'connected on {ip}')
    return ip
    
    
def open_socket(ip):
    
    address = (ip,80)
    connection = socket.socket()
    connection.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    connection.bind(address)
    connection.listen(1)
    return connection


def serve(connection):
    
    state = 'ON'
    pico_led.on()
    while True:
        client = connection.accept()[0]
        request = client.recv(1024)
        request = str(request)
        try:
            request = request.split()[1]
        except IndexError:
            pass
        if request == '/yes':
            pico_led.on()
            print("Yes pressed")
        elif request == '/no':
            pico_led.off()
            print("No pressed")
        with open('index.html','r') as f:
            html = f.read()
        client.send(html)
        client.close()
        
ip = connect()
connection = open_socket(ip)
serve(connection)
