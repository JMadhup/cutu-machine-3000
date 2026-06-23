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

def webpage(state):
    
    html = """<!DOCTYPE html>
    <html lang="en">
    <head>
      <meta charset="UTF-8" />
      <meta name="viewport" content="width=device-width, initial-scale=1.0"/>
      <title>Welcome</title>
      <style>
        *, *::before, *::after {
          margin: 0; padding: 0; box-sizing: border-box;
        }

        :root {
          --cream: #f5f0e8;
          --gold: #c9a96e;
          --gold-light: #e8d5a3;
          --deep: #1a1208;
          --muted: #8a7560;
        }

        html, body {
          height: 100%;
          background: var(--deep);
          color: var(--cream);
          font-family: Georgia, 'Times New Roman', serif;
          overflow: hidden;
        }

        /* Radial warm glow */
        body::after {
          content: '';
          position: fixed;
          inset: 0;
          background: radial-gradient(ellipse 70% 60% at 50% 40%, rgba(201,169,110,0.10) 0%, transparent 70%);
          pointer-events: none;
          z-index: 0;
        }

        .page {
          position: relative;
          z-index: 1;
          height: 100vh;
          display: flex;
          flex-direction: column;
          align-items: center;
          justify-content: center;
        }

        /* Decorative ornament */
        .ornament {
          display: flex;
          align-items: center;
          gap: 18px;
          margin-bottom: 38px;
        }

        .ornament-line {
          width: 80px;
          height: 1px;
          background: linear-gradient(to right, transparent, var(--gold));
        }
        .ornament-line.right {
          background: linear-gradient(to left, transparent, var(--gold));
        }

        .ornament-diamond {
          width: 7px; height: 7px;
          background: var(--gold);
          transform: rotate(45deg);
        }

        .ornament-dot {
          width: 3px; height: 3px;
          background: var(--gold-light);
          border-radius: 50%;
        }

        /* Eyebrow label */
        .eyebrow {
          font-size: 0.68rem;
          letter-spacing: 0.35em;
          color: var(--gold);
          text-transform: uppercase;
          margin-bottom: 20px;
        }

        /* Main heading */
        .welcome {
          font-size: clamp(2.4rem, 7vw, 5rem);
          font-weight: normal;
          line-height: 1.1;
          letter-spacing: 0.04em;
          text-align: center;
          color: var(--cream);
        }

        .welcome em {
          font-style: italic;
          color: var(--gold-light);
        }

        /* Subtitle */
        .subtitle {
          margin-top: 18px;
          font-size: 1rem;
          font-weight: normal;
          color: var(--muted);
          letter-spacing: 0.15em;
          font-style: italic;
        }

        /* Divider */
        .divider {
          width: 1px;
          height: 50px;
          background: linear-gradient(to bottom, transparent, var(--gold), transparent);
          margin: 40px 0;
        }

        /* Prompt text */
        .prompt {
          font-size: 0.72rem;
          letter-spacing: 0.3em;
          color: var(--muted);
          text-transform: uppercase;
          margin-bottom: 28px;
        }

        /* Buttons */
        .buttons {
          display: flex;
          gap: 22px;
        }

        .btn {
          position: relative;
          padding: 14px 52px;
          font-family: Georgia, 'Times New Roman', serif;
          font-size: 0.75rem;
          letter-spacing: 0.3em;
          text-transform: uppercase;
          cursor: pointer;
          border: none;
          outline: none;
          transition: all 0.3s ease;
        }

        /* YES button */
        .btn-yes {
          background: linear-gradient(135deg, #c9a96e 0%, #a8803a 100%);
          color: var(--deep);
          box-shadow: 0 4px 24px rgba(201,169,110,0.18);
        }

        .btn-yes:hover {
          background: linear-gradient(135deg, #e8d5a3 0%, #c9a96e 100%);
          box-shadow: 0 8px 36px rgba(201,169,110,0.38);
          transform: translateY(-2px);
        }

        .btn-yes:active { transform: translateY(0); }

        /* NO button */
        .btn-no {
          background: transparent;
          color: var(--gold);
          border: 1px solid rgba(201,169,110,0.45);
        }

        .btn-no:hover {
          border-color: var(--gold);
          color: var(--cream);
          box-shadow: 0 4px 24px rgba(201,169,110,0.12);
          transform: translateY(-2px);
        }

        .btn-no:active { transform: translateY(0); }

        /* Bottom ornament */
        .ornament-bottom {
          margin-top: 56px;
        }
      </style>
    </head>
    <body>
      <div class="page">

        <div class="ornament">
          <div class="ornament-dot"></div>
          <div class="ornament-line"></div>
          <div class="ornament-diamond"></div>
          <div class="ornament-line right"></div>
          <div class="ornament-dot"></div>
        </div>

        <p class="eyebrow">A warm greeting</p>

        <h1 class="welcome">Welcome,&nbsp;<em>cutu ji</em></h1>

        <p class="subtitle">It is a pleasure to have you here</p>

        <div class="divider"></div>

        <p class="prompt">Answer the questions on the small screen using these buttons</p>

        <div class="buttons">
          <button class="btn btn-yes" onclick="handleYes()">Yes</button>
          <button class="btn btn-no"  onclick="handleNo()">No</button>
        </div>

        <div class="ornament-bottom">
          <div class="ornament">
            <div class="ornament-dot"></div>
            <div class="ornament-line"></div>
            <div class="ornament-diamond"></div>
            <div class="ornament-line right"></div>
            <div class="ornament-dot"></div>
          </div>
        </div>

      </div>

      <script>
        function handleYes() {
          fetch('/yes');
        }
        function handleNo() {
          fetch('/no');
        }
      </script>
    </body>
    </html>

    """
    return str(html)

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
        html = webpage(state)
        client.send(html)
        client.close()
        
ip = connect()
connection = open_socket(ip)
serve(connection)