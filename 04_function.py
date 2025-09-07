##  8-9. Messages:
def show_messages(messages):
    for message in messages:
        print(message)

messages = [
    'Message1 from Aditya', 
    'Message2 from Akila', 
    'Message3 from Bjorn'
    ]
show_messages(messages=messages)

## 8-10. Sending Messages:
def send_messages(msg_list_0, msg_list_1):
    while msg_list_0:
        current_msg = msg_list_0.pop()
        print(f'Moving this message to new list: {current_msg}')
        msg_list_1.append(current_msg)
    
messages = [
    'Message1 from Aditya', 
    'Message2 from Akila', 
    'Message3 from Bjorn'
    ]
sent_messages = []
print('\nBEFORE')
print(messages)
print(sent_messages)

send_messages(messages, sent_messages)

print('\nAFTER')
print(messages)
print(sent_messages)

##  8-11. Archived Messages:
messages = [
    'Message1 from Aditya', 
    'Message2 from Akila', 
    'Message3 from Bjorn'
    ]
sent_messages = []

copy_messages = messages[:]

print('\nBEFORE')
print(messages)
print(sent_messages)

send_messages(copy_messages, sent_messages)

print('\nAFTER')
print(messages)
print(sent_messages)