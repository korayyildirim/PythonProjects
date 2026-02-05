import imaplib
import email
import os
from dotenv import load_dotenv
from email.header import decode_header
from bs4 import BeautifulSoup
import re
load_dotenv()

def clean_text(text):
    #Cleans the Provided Strings
    soup = BeautifulSoup(text,"html.parser")
    text = soup.text.replace("\u00AD", "")  # Removes SOft Hyphen for better readability 
    text = re.sub(r'\w+:\/{2}[\d\w-]+(\.[\d\w-]+)*(?:(?:\/[^\s/]*))*',"",text) # removes Links
    text = re.sub(r'[^a-zA-Z0-9 äüöÄÜÖ]',"",text).strip()    # removes non word characters
    text = re.sub(r"\s+", " ", text) # removes unnecessary spaces

    return text 

# Load environment data 
email_address = os.getenv("EMAIL")
password = os.getenv("PASSWORD")
imap_server = "imap.web.de"

imap = imaplib.IMAP4_SSL(imap_server)
imap.login(email_address,password)
_,messages  = imap.select("Inbox")
messages = int(messages[0])

N = 1 #Number of Emails to load
#_, msgnums = imap.search(None, "ALL")

#go through emails
for i in range(messages , messages -N, -1):
    _, data = imap.fetch(str(i) ,"(RFC822)")
    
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
                        print(decoded_subject)
                        decoded_subject += x[0].decode('utf-8')
                else:
                    decoded_subject += x[0]
            # print(f"Message Number: {i}")
            print("_______________________________________________________________")
            print(f"From: {msg.get('From')}")
            print("_______________________________________________________________")
            print(f"To: {msg.get('To')}")
            print("_______________________________________________________________")
            # print(f"BCC: {msg.get('BCC')}")
            # print("_______________________________________________________________")
            print(f"Date: {msg.get('Date')}")
            print("_______________________________________________________________")
            print(f"Subject:{decoded_subject}")
            print("_______________________________________________________________")

            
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
                    print(f"Content Type: {content_type}")
                    if content_type ==  "text/plain":
                        # print text/plain emails and skip attachments
                        print(clean_text(body))
                    elif content_type ==  "text/html":
                        print(clean_text(body))
                        
            else:
                # extract content type of email
                content_type = msg.get_content_type()
                # get the email body
                body = msg.get_payload(decode=True).decode()
                if content_type == "text/html":
                    # print only text email parts
                    body = clean_text(body)
                    #print(body)
            print("*****************************************************************")
    # print(f"Message Number: {i}")
    # print("_______________________________________________________________")
    # print(f"From: {message.get('From')}")
    # print("_______________________________________________________________")
    # print(f"To: {message.get('To')}")
    # print("_______________________________________________________________")
    # print(f"BCC: {message.get('BCC')}")
    # print("_______________________________________________________________")
    # print(f"Date: {message.get('Date')}")
    # print("_______________________________________________________________")
    # print(f"Subject:{message.get('Subject')} ")
    # print("_______________________________________________________________")
    # print("Content: ")
    # for part in message.walk():
    #     if part.get_content_type() =="text/plain":
    #         print(part.as_string())
    #     #print(part.as_string())



# close the connection and logout
imap.close()
imap.logout()