from PIL import Image

# ascii characters used to build the output text
ASCII_CHARS = ["@", "#", "S", "%", "?", "*", "+", ";", ":", ",", "."]

# resize image according to a new width, correcting for tall characters
def resize_image(image, new_width=100):
    old_width, old_height = image.size
    aspect_ratio = old_height / float(old_width)
    new_height = max(1, int(aspect_ratio * new_width * 0.5))
    return image.resize((new_width, new_height))

# convert each pixel to grayscale
def grayify(image):
    return image.convert("L")

# convert pixels to a string of ASCII characters
def pixels_to_ascii(image):
    pixels = image.getdata()
    return "".join([ASCII_CHARS[pixel // 25] for pixel in pixels])


def main():
    # attempt to open image from user-input
    path = input("Enter a valid pathname to an image:\n")
    try:
        image = Image.open(path)
    except (OSError, ValueError):
        print(path, "is not a valid pathname to an image.")
        return

    # convert image to ascii
    new_image_data = pixels_to_ascii(grayify(resize_image(image)))

    # format
    pixel_count = len(new_image_data)
    ascii_image = "\n".join(new_image_data[i:(i + 100)] for i in range(0, pixel_count, 100))

    # print result
    print(ascii_image)

    # save result to "ascii_image.txt"
    with open("ascii_image.txt", "w") as f:
        f.write(ascii_image)


main()
