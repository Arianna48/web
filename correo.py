import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

def enviar_recordatorio(correo_paciente, hora, medicamento):
    remitente = "tucorreo@gmail.com"
    contraseña = "tu_contraseña"  

    mensaje = MIMEMultipart("alternative")
    mensaje["Subject"] = "Recordatorio de Medicación"
    mensaje["From"] = remitente
    mensaje["To"] = correo_paciente

    texto = f"Hola, este es un recordatorio: debe tomar su pastilla de {medicamento} a las {hora}."
    mensaje.attach(MIMEText(texto, "plain"))

    try:
        with smtplib.SMTP_SSL("smtp.gmail.com", 465) as servidor:
            servidor.login(remitente, contraseña)
            servidor.sendmail(remitente, correo_paciente, mensaje.as_string())
        print("📧 Recordatorio enviado con éxito")
    except Exception as e:
        print("❌ Error al enviar el correo:", e)