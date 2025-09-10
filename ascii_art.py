import argparse
import pyfiglet
from PIL import Image

# --- Text to ASCII Art ---
def text_to_ascii(text, font="slant"):
    ascii_banner = pyfiglet.figlet_format(text, font=font)
    return ascii_banner

# --- Image to ASCII Art ---
def image_to_ascii(image_path, width=100):
    chars = ["@", "#", "S", "%", "?", "*", "+", ";", ":", ",", "."]
    try:
        img = Image.open(image_path)
    except Exception as e:
        return f"Error opening image: {e}"

    # Resize based on aspect ratio
    aspect_ratio = img.height / img.width
    new_height = int(aspect_ratio * width * 0.55)
    img = img.resize((width, new_height))
    img = img.convert("L")  # convert to grayscale

    ascii_art = ""
    for y in range(img.height):
        for x in range(img.width):
            pixel = img.getpixel((x, y))
            ascii_art += chars[pixel // 25]
        ascii_art += "\n"
    return ascii_art

# --- Main CLI ---
if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="ASCII Art Generator")
    parser.add_argument("--text", type=str, help="Text to convert to ASCII")
    parser.add_argument("--mode", type=str, choices=["text", "image"], required=True, help="Choose text or image mode")
    parser.add_argument("--font", type=str, default="slant", help="Font for text mode")
    parser.add_argument("--image", type=str, help="Path to image for ASCII conversion")
    parser.add_argument("--width", type=int, default=100, help="Width of ASCII image")
    parser.add_argument("-o", "--output", type=str, help="Save result to a file")

    args = parser.parse_args()

    if args.mode == "text":
        if not args.text:
            print("⚠️ Please provide text using --text")
        else:
            result = text_to_ascii(args.text, args.font)

    elif args.mode == "image":
        if not args.image:
            print("⚠️ Please provide an image path using --image")
        else:
            result = image_to_ascii(args.image, args.width)

    else:
        result = "⚠️ Invalid mode!"

    # Print result
    print(result)

    # Save to file if requested
    if args.output:
        with open(args.output, "w", encoding="utf-8") as f:
            f.write(result)
        print(f"✅ Saved ASCII art to {args.output}")
