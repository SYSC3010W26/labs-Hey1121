from PIL import Image, ImageChops, ImageFilter

#Takes in image1 and image2 locations and t1
#returns a Boolean indicating if a "person” is in the image based on t1
def person_detected(image1_file,image2_file, t1):
    img1 = Image.open(image1_file).convert('L') #grayscaled
    img2 = Image.open(image2_file).convert('L')

    diff = ImageChops.difference(img1, img2) #subtract
    
    thresh = diff.point(lambda p: 255 if p > 25 else 0)
    
    white_pixels = list(thresh.getdata()).count(255)
    total_pixels = thresh.width * thresh.height
    change_percentage = (white_pixels / total_pixels) * 100 #get difference as a percentage
    
    return change_percentage > t1
