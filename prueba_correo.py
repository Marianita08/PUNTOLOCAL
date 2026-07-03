import smtplib
import ssl
from email.mime.text import MIMEText

def enviar_correo():
    sender = 'somospuntolocal@gmail.com'
    password = 'svvqinhhccyispvk'
    receiver = 'mariianas83@gmail.com'  # Cambiá por tu correo

    # Crear el mensaje
    msg = MIMEText('Correo de prueba desde PuntoLocal. Metodo MIMEText!', 'plain', 'utf-8')
    msg['Subject'] = 'Prueba MIMEText desde archivo'
    msg['From'] = sender
    msg['To'] = receiver

    # Contexto SSL sin verificación
    context = ssl.create_default_context()
    context.check_hostname = False
    context.verify_mode = ssl.CERT_NONE

    try:
        print("📧 Conectando a Gmail...")
        server = smtplib.SMTP_SSL('smtp.gmail.com', 465, context=context)
        print("🔐 Iniciando sesión...")
        server.login(sender, password)
        print("📤 Enviando mensaje...")
        server.send_message(msg)
        server.quit()
        print("✅ Correo enviado correctamente!")
        print("📬 Revisá tu bandeja de entrada y SPAM.")
    except Exception as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    enviar_correo()