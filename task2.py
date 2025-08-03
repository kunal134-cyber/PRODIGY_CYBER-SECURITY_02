from PIL import Image
import os

# Encrypt image by modifying pixel values
def encrypt_image(image_path, shift=50, output_path="encrypted_image.png"):
    try:
        img = Image.open(image_path)
        pixels = img.load()
        width, height = img.size

        for x in range(width):
            for y in range(height):
                r, g, b = pixels[x, y]
                # Simple mathematical manipulation (with wrap-around using modulo 256)
                pixels[x, y] = ((r + shift) % 256, (g + shift) % 256, (b + shift) % 256)

        img.save(output_path)
        print(f" Image encrypted and saved as {output_path}")
    except Exception as e:
        print(f" Error: {e}")

# Decrypt image by reversing the pixel changes
def decrypt_image(image_path, shift=50, output_path="decrypted_image.png"):
    try:
        img = Image.open(image_path)
        pixels = img.load()
        width, height = img.size

        for x in range(width):
            for y in range(height):
                r, g, b = pixels[x, y]
                # Reverse operation
                pixels[x, y] = ((r - shift) % 256, (g - shift) % 256, (b - shift) % 256)

        img.save(output_path)
        print(f" Image decrypted and saved as {output_path}")
    except Exception as e:
        print(f" Error: {e}")

# Main program loop
def main():
    print("Image Encryption Tool - Prodigy Infotech")
    print("1. Encrypt Image")
    print("2. Decrypt Image")
    choice = input("Choose an option (1/2): ").strip()

    image_path = input("Enter path to image file: ").strip()
    shift_value = input("Enter shift value (default 50): ").strip()
    shift_value = int(shift_value) if shift_value else 50

    if not os.path.exists(image_path):
        print(" File does not exist.")
        return

    if choice == '1':
        encrypt_image(image_path, shift_value)
    elif choice == '2':
        decrypt_image(image_path, shift_value)
    else:
        print(" Invalid choice.")

if __name__ == "__main__":
    main()
