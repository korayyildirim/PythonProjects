import imaplib
import email
import os
from email.header import decode_header
from bs4 import BeautifulSoup
import re
from dotenv import load_dotenv
from Email import Email
from typing import Iterator

class Email_Loader:
    """Class for Holding the Functionality for loading emails from imap server.
    """
    def __init__(self,email_address: str, password: str, imap_server: str,character_limit:int =1000) -> None :
        """Initializer Function of Email_Loader.

        Parameters
        ----------
        email_address : str
            The email address u want to load emails from.
        password : str
            User password.
        imap_server : str
            Address of the Imap server.
        character_limit : int
            Sets an limit to the displayed body of the mail
        """
        self.character_limit = 1000
        self.email_address = email_address
        self.password = password
        self.imap_server = imap_server

    def connect_to_server(self, mailbox: str = "INBOX") -> None :
        """Connects the Email_Loader Class to the Provided mailbox.

        Parameters
        ----------
        mailbox : str, optional
            Name of the desired mailbox, by default "INBOX"
        """
        self.imap = imaplib.IMAP4_SSL(self.imap_server)
        self.imap.login(self.email_address, self.password)
        _,messages  = self.imap.select(mailbox)
        self.messages = int(messages[0])
        print(f"Connected to {mailbox}")

    def clean_text(self,text: str)-> str :
        """Cleans the text from unnecessary characters and strings like links and html tags.

        Parameters
        ----------
        text : str
            _description_

        Returns
        -------
        str
            Cleaned text.
        """
        soup = BeautifulSoup(text,"html.parser")
        text = soup.text.replace("\u00AD", "")  # Removes SOft Hyphen for better readability 
        text = re.sub(r'\w+:\/{2}[\d\w-]+(\.[\d\w-]+)*(?:(?:\/[^\s/]*))*',"",text) # removes Links
        text = re.sub(r'[^a-zA-Z0-9 äüöÄÜÖß]'," ",text).strip()    # removes non word characters
        text = re.sub(r"\s+", " ", text) # removes unnecessary spaces

        return text 
    
    def load_emails(self, number_of_mails:int = 1,search_key:str = "FROM",search_string:str="") -> list :
        """Loads the Number of Emails desired, after cleaning with meta info and returns them as a List.
            Default Loads all Messages from Newest to oldest. Specify search parameters for specific mails.
            Example for date search_key = "Before", search_string = "1-Feb-2026" 
            Find the specification of the Search Command here https://www.rfc-editor.org/rfc/rfc3501#section-6.4.4 .

        Parameters
        ----------
        number_of_mails : int, optional
            Number of Mail wanted, by default 1
        search_key : str, optional
            Specify ur search parameter
        search_string: str, optional
            string to look for 

        Returns
        -------
        list
            list of mails fetched as type Email 
        """
        # if search_string == "":
        #     typ, searched_messages = self.imap.search(None, search_key)
        # else:
        
        typ, searched_messages = self.imap.search(None, search_key,f'"{search_string}"')

        searched_list=searched_messages[0].decode('utf-8').split()
        email_list = []
        # for i in range(self.messages , self.messages - number_of_mails, -1):
        for i in range(len(searched_list),len(searched_list)-number_of_mails,-1):
            _, data = self.imap.fetch(str(i) ,"(RFC822)")
            for response in data:

                if isinstance(response,tuple):

                    msg = email.message_from_bytes(response[1])
                    subject= decode_header(msg["Subject"])
                    #print(f"{subject}")
                    decoded_subject = ""
                    # Decode subject
                    for x in subject:
                        if isinstance(x[0], bytes):
                            if(x[1] is not None):
                            # if it's a bytes, decode to str
                                decoded_subject+=x[0].decode(x[1])
                            else:
                                # if no decoder is provided default to utf-8
                                decoded_subject += x[0].decode('utf-8')
                        else:
                            decoded_subject += x[0]
                    #TODO Remove this

                    # For multipart emails
                    if msg.is_multipart():

                        # iterate over email parts
                        for part in msg.walk():

                            # extract content type of email
                            content_type = part.get_content_type()
                            content_disposition = str(part.get("Content-Disposition"))
                            
                            try:
                                # get the email body
                                body = part.get_payload(decode=True).decode()
                            except:

                                pass

                            if content_type ==  "text/plain":
                                # print text/plain emails and skip attachments
                                body = self.clean_text(body)
                            elif content_type ==  "text/html":
                                #prints html types
                                body = self.clean_text(body)
                                
                    else:
                        # extract content type of email
                        content_type = msg.get_content_type()
                        # get the email body
                        body = msg.get_payload(decode=True).decode()
                        if content_type == "text/html":
                            # print only text email parts
                            body = self.clean_text(body)
                            #print(body)
                    # print(f"From: {msg.get('From')}")
                    # print("_______________________________________________________________")
                    # print(f"Date: {msg.get('From')}")
                    # print("_______________________________________________________________")
                    # print(f"Subject: {decoded_subject}")
                    # print("_______________________________________________________________")
                    # print("\n" + body[:self.character_limit] + "\n")
                    # print("*****************************************************************")
            email_list.append(Email(msg.get('From'),msg.get('From'),decoded_subject,body[:self.character_limit]))
        return email_list



    def logout(self):
        """logout function prints goodbye message of server
        """
        self.imap.close()
        print(self.imap.logout()[0])

# Testing Area
# load_dotenv()
# email_address = os.getenv("EMAIL")
# password = os.getenv("PASSWORD")
# imap_server = "imap.web.de"
# email_loader = Email_Loader(email_address,password,imap_server)
# email_loader.connect_to_server("INBOX")
# email_list = email_loader.load_emails(2)
# print([email.to_dict() for email in email_list])
# email_loader.logout()
# email_list = iter
# print(type(email_list))
# def x(number_of_mails):
#     global email_list
#     load_dotenv()
#     email_address = os.getenv("EMAIL")
#     password = os.getenv("PASSWORD")
#     imap_server = "imap.web.de"
#     email_loader = Email_Loader(email_address,password,imap_server)
#     email_loader.connect_to_server("INBOX")
#     email_list = email_loader.load_emails(number_of_mails)
#     email_list = iter(email_list)
#     print(type(email_list))
# def load_from_iterator():
#     """Call this function to go over the emails iterator"""
#     global email_list
#     print(type(email_list))
#     return next(email_list)

# y= load_from_iterator()
# print(y.to_dict())
