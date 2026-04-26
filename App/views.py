from django.core.mail import send_mail, get_connection
from django.http import HttpResponse

def send_email_view(request):
    connection = get_connection(
        backend='django.core.mail.backends.smtp.EmailBackend',
        host='smtp.gmail.com',
        port=587,
        username='bebiashvili.dachi@gmail.com',
        password='aglf lyyg qxbk erqg',
        use_tls=True,
    )

    send_mail(
        subject='SMTP Test',
        message='mas sauketeso maswavlebeli cart samyaroshi, vwuxvar rom shemdegi wlidan tqvenatn ertad argar viqnnbei.',
        from_email='khomainfooo@gmail.com',
        recipient_list=['giokhomaa@gmail.com'],
        connection=connection,
        fail_silently=False,
    )

    return HttpResponse("Email sent successfully!")