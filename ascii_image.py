from PIL import Image

def main() -> bool :
    try :
        path = input("Enter an Image Path : ").strip()
        image = Image.open(path , "r")
        new_width = int(input("Enter Width of Ascii Art (default 100) : ").strip() or 100)
        image , new_height = imageresize(image , new_width)
        image = grayconvert(image)
        asciilettersdata = pixelstoascii(image)
        return showart(asciilettersdata , new_height , new_width)

    except ValueError:
        print("Enter a valid integer as a width!")
        return False
    except FileNotFoundError:
        print(f"File caen't be found on {path}")
        return False
    
def imageresize(image , new_width = 100) -> Image :
    width , height = image.size
    ratio = height / width
    new_height = int(ratio * new_width * 0.5)

    image = image.resize((new_width , new_height))
    print("Image resized")
    return image , new_height

def grayconvert(image) -> Image :
    image = image.convert("L")
    print("Converted to grayscale")
    return image

def pixelstoascii(image) -> str :
    pixelsdata = image.get_flattened_data()
    #"@%#*+=-:. "
    #" .:-=+*#%@"
    #"@%#WM8B$0QOZmwqpdbkhao*+=-:. "
    #" .:-=+*oahkbdpqwmZOQ0$B8MW#%@"
    #" .,:;i1tfLCG08@#"
    #"#@80GCLft1i;:,. "
    ASCIIchar = " .,:;i1tfLCG08@#"
    asciidata = [pix*(len(ASCIIchar) - 1)//255    for pix in pixelsdata ]
    asciilettersdata = "".join([ASCIIchar[index] for index in asciidata ])
    return asciilettersdata

def showart(asciilettersdata , new_height , new_width) -> bool :
    toprint = "\n".join([asciilettersdata[i : i + new_width] for i in range(0 , new_height*new_width , new_width)])
    print(toprint)
    return True

if __name__ == "__main__" :
    while True :
        if main() :
            a = input("Convert Another Image ? (y/n) : ").strip().lower()
            if a == 'y' :
                continue
            else:
                break