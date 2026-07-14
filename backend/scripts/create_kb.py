from reportlab.platypus import SimpleDocTemplate, Paragraph
from reportlab.lib.styles import getSampleStyleSheet
import os

styles = getSampleStyleSheet()

KB_FOLDER = os.path.join(os.path.dirname(__file__), "../../knowledge_base")
os.makedirs(KB_FOLDER, exist_ok=True)

documents = {
    "FAQ.pdf": """
TechMart Electronics - Frequently Asked Questions

Q1. How can I track my order?
You can track your order from your account dashboard.

Q2. How do I contact customer support?
Email: support@techmart.com
Phone: +1-800-555-1000

Q3. What payment methods are accepted?
Credit Card, Debit Card, PayPal and UPI.

Q4. What are your support hours?
Monday to Friday, 9 AM to 6 PM.
""",

    "RefundPolicy.pdf": """
Refund Policy

Customers can request a refund within 30 days of purchase.

Refunds are processed within 5-7 business days.

Digital subscriptions are refundable only within 7 days.
""",

    "ShippingPolicy.pdf": """
Shipping Policy

Standard Shipping: 5-7 business days

Express Shipping: 2-3 business days

Orders above $100 qualify for free shipping.
""",

    "Warranty.pdf": """
Warranty Policy

All electronic products include a one-year manufacturer warranty.

Physical damage is not covered.

Warranty claims require the original invoice.
""",

    "Pricing.pdf": """
Pricing Plans

Basic Plan
$9.99/month

Premium Plan
$19.99/month

Enterprise Plan
Contact Sales
""",

    "Products.pdf": """
Products

Smart Laptop X1

Wireless Earbuds Pro

4K Smart Monitor

Mechanical Keyboard

Gaming Mouse
""",

    "InstallationGuide.pdf": """
Installation Guide

Step 1:
Download the installer.

Step 2:
Run setup.exe

Step 3:
Login with your account.

Step 4:
Activate your license.
""",

    "UserManual.pdf": """
User Manual

Navigate using the dashboard.

Manage subscriptions from Settings.

Update your profile from Account.

Contact support anytime from Help Center.
"""
}

for filename, content in documents.items():
    path = os.path.join(KB_FOLDER, filename)

    pdf = SimpleDocTemplate(path)

    story = []

    for line in content.strip().split("\n"):
        story.append(Paragraph(line, styles["BodyText"]))

    pdf.build(story)

print("✅ All Knowledge Base PDFs created successfully!")