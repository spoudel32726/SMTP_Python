from socket import *

# -----------------------------
# Message setup
# -----------------------------
msg = "\r\nI love computer networks!"
endmsg = "\r\n.\r\n"

# -----------------------------
# Mail server configuration
# -----------------------------
# MailHog runs on localhost (127.0.0.1) and listens on port 1025 by default
mailserver = "localhost"

# -----------------------------
# Create socket and connect
# -----------------------------
clientSocket = socket(AF_INET, SOCK_STREAM)
clientSocket.connect((mailserver, 1025))

recv = clientSocket.recv(1024).decode()
print(recv)
if recv[:3] != '220':
    print('220 reply not received from server.')

# -----------------------------
# Send HELO command
# -----------------------------
heloCommand = 'HELO Alice\r\n'
clientSocket.send(heloCommand.encode())
recv1 = clientSocket.recv(1024).decode()
print(recv1)
if recv1[:3] != '250':
    print('250 reply not received from server.')

# -----------------------------
# MAIL FROM command
# -----------------------------
mailFrom = "MAIL FROM:<alice@example.com>\r\n"
clientSocket.send(mailFrom.encode())
recv2 = clientSocket.recv(1024).decode()
print(recv2)
if recv2[:3] != '250':
    print('250 reply not received from server.')

# -----------------------------
# RCPT TO command
# -----------------------------
rcptTo = "RCPT TO:<bob@example.com>\r\n"
clientSocket.send(rcptTo.encode())
recv3 = clientSocket.recv(1024).decode()
print(recv3)
if recv3[:3] != '250':
    print('250 reply not received from server.')

# -----------------------------
# DATA command
# -----------------------------
data = "DATA\r\n"
clientSocket.send(data.encode())
recv4 = clientSocket.recv(1024).decode()
print(recv4)
if recv4[:3] != '354':
    print('354 reply not received from server.')

# -----------------------------
# Send message data
# -----------------------------
clientSocket.send(msg.encode())

# -----------------------------
# End message with period
# -----------------------------
clientSocket.send(endmsg.encode())
recv5 = clientSocket.recv(1024).decode()
print(recv5)
if recv5[:3] != '250':
    print('250 reply not received from server.')

# -----------------------------
# QUIT command
# -----------------------------
quitCommand = "QUIT\r\n"
clientSocket.send(quitCommand.encode())
recv6 = clientSocket.recv(1024).decode()
print(recv6)
if recv6[:3] != '221':
    print('221 reply not received from server.')

# -----------------------------
# Close socket
# -----------------------------
clientSocket.close()
