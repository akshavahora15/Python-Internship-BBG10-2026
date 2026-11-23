class Notification:
    def send(self):
        print("message")

class EmailNotification(Notification):
    def send(self):
        print("Sending Email Notification: Check your inbox!")

class SMSNotification(Notification):
    def send(self):
        print("Sending SMS Notification: Check your messages!")

notifications = [
    Notification(),
    EmailNotification(),
    SMSNotification()
]

for n in notifications:
    n.send()