from django.core.mail import EmailMessage
from django.conf import settings


def generate_new_product_alert():
    html_content = '''
<!DOCTYPE html>
<html>
<head>
<meta charset="UTF-8">
<title>Thank You</title>
</head>
<body style="margin:0; padding:0; font-family:Segoe UI, sans-serif; background:transparent;">

<table width="100%" cellspacing="0" cellpadding="0" bgcolor="transparent" style="padding:30px 0;">
<tr>
    <td align="center">

        <!-- CARD -->
        <table width="600" cellpadding="0" cellspacing="0" bgcolor="transparent" style="border-radius:20px; overflow:hidden; box-shadow:0 15px 40px rgba(0,0,0,0.15);">
            
            <!-- HEADER (narrow) -->
            <tr>
                <td align="center">
                    <table cellpadding="0" cellspacing="0" style="width:280px; margin:0 auto; background:linear-gradient(135deg,#4facfe,#00f2fe)">
                        <tr>
                            <td align="center" style="padding:40px; color:#fff;">
                                <img src="http://172.19.1.254:8000/static/images/prokfile/user-logo.jpg" alt="" width="100" height="100" style="display:block; border-radius:50%; border:3px solid #fff; margin-bottom:10px;">
                                <div style="font-size:22px; font-weight:bold; letter-spacing:1px;">N3T H4NT3R</div>
                            </td>
                        </tr>
                    </table>
                </td>
            </tr>

            <!-- CONTENT -->
            <tr>
                <td style="padding:35px 30px; text-align:center; color:#555;">
                    <h2 style="color:#222; margin-bottom:15px;">Thank You for Your Feedback!</h2>
                    <p>Thank you so much for your kindness and support. I truly appreciate your time and effort. It means a lot to me.</p>
                    <p>Wishing you continued success, good health, and happiness in everything you do.</p>
                    <a href="#" style="display:inline-block; margin-top:25px; padding:14px 30px; border-radius:50px; background:linear-gradient(135deg,#4facfe,#00f2fe); color:#fff; text-decoration:none; font-weight:bold;">Visit Platform</a>
                </td>
            </tr>

            <!-- FOOTER -->
            <tr>
                <td align="center" bgcolor="#f7f9fc" style="padding:20px; font-size:13px; color:#888;">
                    © 2025 N3T H4NT3R. All rights reserved.<br>
                    You received this email because you interacted with our platform.
                </td>
            </tr>

        </table>

    </td>
</tr>
</table>

</body>
</html>
    '''
    return html_content


def Send_to_Customer(email):
    html_content = generate_new_product_alert()

    send_mail = EmailMessage(
        subject="💬 Thank You for Your Feedback!",
        body=html_content,
        from_email=settings.EMAIL_HOST_USER,
        to=[email]
    )
    send_mail.from_email = "N3T H4NT3R"
    send_mail.content_subtype = "html"
    send_mail.send(fail_silently=True)
