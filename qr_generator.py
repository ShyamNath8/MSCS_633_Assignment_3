"""
QR Code Generator Application
Author: Shyam Nath
Company: Biox Systems
Description:
This program generates a QR code from a user-provided URL.
"""

import qrcode


def generate_qr_code(data, filename="qrcode.png"):
    """
    Generates a QR code image from the provided data.

    :param data: URL or text to encode
    :param filename: Output image file name
    """
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_L,
        box_size=10,
        border=4
    )

    qr.add_data(data)
    qr.make(fit=True)

    img = qr.make_image(fill_color="black", back_color="white")
    img.save(filename)

    print(f"QR Code successfully generated and saved as {filename}")


if __name__ == "__main__":
    print("=== QR Code Generator ===")
    url = input("Enter a URL to generate QR Code: ")

    generate_qr_code(url)
