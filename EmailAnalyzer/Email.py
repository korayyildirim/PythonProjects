class Email:
    """Class which holds the information for an email
    """
    def __init__(self,sender:str,date:str,subject:str,content) -> None:

        self.sender = sender
        self.date = date
        self.subject = subject
        self.content = content
    def print(self) -> None:
        print(self.sender)
        print(self.date)
        print(self.subject)
        print(self.content)

    def to_dict(self) -> dict:
        return {
            "sender" : self.sender,
            "date":self.date,
            "subject":self.subject,
            "content":self.content,
        }

email = Email("WEB.DE informiert <neu@mailings.web.de>","Fri, 6 Feb 2026 09:50:04 +0100","koray yildirim, Ihr 15 GB Handytarif für dauerhaft 4,99 € mtl.¹","Hallo Herr yildirim")
print(email.to_dict())