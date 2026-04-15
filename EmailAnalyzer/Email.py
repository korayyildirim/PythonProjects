class Email:
    """Class which holds the information for an email
    """
    def __init__(self,sender:str,date:str,subject:str,body:str) -> None:
        """ Init for Email class

        Parameters
        ----------
        sender : str
            Sender of the mail
        date : str
            Date when the mail was received
        subject : str
            Subject of the mail
        body : _type_
            body of the mail
        """

        self.sender = sender
        self.date = date
        self.subject = subject
        self.body = body

    def to_dict(self) -> dict:
        """Returns the content of the mail as a dictionary

        Returns
        -------
        dict
            Dictionary of the mail
        """
        return {
            "sender" : self.sender,
            "date":self.date,
            "subject":self.subject,
            "content":self.content,
        }
    def print(self):
        """
        Prints out the contents of the mail for better recognizability

        """
        print(f"\nFrom: {self.sender}")
        print("_______________________________________________________________")
        print(f"Date: {self.date}")
        print("_______________________________________________________________")
        print(f"Subject: {self.subject}")
        print("_______________________________________________________________")
        print("\n" + self.body + "\n")
        print("*****************************************************************")

# email = Email("WEB.DE informiert <neu@mailings.web.de>","Fri, 6 Feb 2026 09:50:04 +0100","koray yildirim, Ihr 15 GB Handytarif für dauerhaft 4,99 € mtl.¹","Hallo Herr yildirim")
# email.print()