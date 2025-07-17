"""from flask_mail import Mail, Message
from app import app
from dotenv import load_dotenv
import os

load_dotenv()

# configuration of mail
app.config['MAIL_SERVER']='smtp.gmail.com'
app.config['MAIL_PORT'] = 465
app.config['MAIL_USERNAME'] = 'maham99.pk@gmail.com'
app.config['MAIL_PASSWORD'] = os.environ.get('GMAIL_PASSWORD')
app.config['MAIL_USE_TLS'] = False
app.config['MAIL_USE_SSL'] = True
mail = Mail(app)
 
# message object mapped to a particular URL ‘/’
@app.route("/mail")
def mail_send():
   msg = Message(
                'Hello',
                sender ='maham99.pk@gmail.com',
                recipients = ['maham99.pk@gmail.com']
               )
   msg.body = 'Hello Flask message sent from Flask-Mail'
   mail.send(msg)
   return 'Sent'

"""