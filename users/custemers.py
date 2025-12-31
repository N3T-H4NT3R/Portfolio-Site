from django.core.mail import EmailMessage
from django.conf import settings


def generate_new_product_alert():
    html_content = '''
    <html>
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Thank You for Your Feedback!</title>
        <style>
            body {
                font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
                background-color: #f2f5f9;
                margin: 0;
                padding: 0;
            }
            .email-wrapper {
                width: 100%;
                padding: 40px 0;
                background-color: #f2f5f9;
            }
            .container {
                background-color: #ffffff;
                max-width: 600px;
                margin: 0 auto;
                border-radius: 10px;
                overflow: hidden;
                box-shadow: 0 4px 12px rgba(0, 0, 0, 0.1);
            }
            .header {
                background: linear-gradient(135deg, #007bff, #00c6ff);
                color: white;
                padding: 25px;
                text-align: center;
            }
            .header h1 {
                margin: 0;
                font-size: 26px;
            }
            .content {
                padding: 30px 25px;
                text-align: center;
                color: #333;
            }
            .content h2 {
                color: #007bff;
                margin-bottom: 15px;
            }
            .content p {
                font-size: 16px;
                color: #555;
                line-height: 1.6;
            }
            .btn {
                display: inline-block;
                background-color: #007bff;
                color: #fff !important;
                padding: 12px 25px;
                border-radius: 5px;
                text-decoration: none;
                font-weight: bold;
                transition: background-color 0.3s ease;
                margin-top: 20px;
            }
            .btn:hover {
                background-color: #0056b3;
            }
            .footer {
                background-color: #f7f7f7;
                color: #888;
                text-align: center;
                padding: 15px;
                font-size: 13px;
            }
        </style>
    </head>

    <body>
        <div class="email-wrapper">
            <div class="container">
                <div class="header">
                    <h1>🌟 N3T H4NT3R</h1>
                </div>
                <div class="content">
                    <h2>Thank You for Your Feedback!</h2>
                    <p>Thank you so much for your kindness and support. I truly appreciate the time, effort, and consideration you have given. It means a great deal to me, and I am sincerely grateful. Wishing you continued success, good health, and happiness in all that you do.</a>
                </div>
                <div class="footer">
                    © 2025 N3T H4NT3R. All rights reserved.<br>
                    You received this email because you interacted with our platform.
                </div>
            </div>
        </div>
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
