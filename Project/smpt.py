import smtplib
import os
from dotenv import load_dotenv
import logging

load_dotenv()
logging.basicConfig(level=logging.INFO)

login = os.environ['LOGIN']
password = os.environ['PASSWORD']

server = smtplib.SMTP_SSL('smtp.gmail.com', 465)
server.login(login, password)

sender = "a12866923@gmail.com"
beneficiary = "ilybueface@gmail.com"
subject = "Блокировка на нашем сайте"
content_type = "Content-Type: text/plain; charset='UTF-8'"
message = "Здравствуйте, Петр Мы заметили подозрительную активность от вашего лица и в целях безопасности вынуждены заблокировать ваш аккаунт"

letter = "From: {0}\nTo: {1}\nSubject: {2}\n{3}\n\n{4}".format(sender, beneficiary, subject, content_type, message).encode("utf-8")

server.sendmail(sender, beneficiary, letter)
server.quit()
logging.info(letter)