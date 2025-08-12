import PIL
from PIL import Image

befor=Image.open(r"C:\Users\EL-DABBAH\OneDrive\Desktop\my tasks\python tasks\image.jpg")  # Open image file
wiedth,hight=befor.size  # Get width and height of the image

quarter_wiedth=wiedth // 4  # Calculate one quarter of the width

balckpart=Image.new("RGB" ,( quarter_wiedth,hight),(0,0,0))  # Create a black rectangle (quarter width x height)

befor.paste(balckpart,(0,0))  # Paste the black rectangle onto the original image at top-left corner (0,0)

befor.save(r"C:\Users\EL-DABBAH\OneDrive\Desktop\my tasks\python tasks\image2.jpg")  # Save the edited image as a new file

print ("the editted image",befor)  # Print confirmation with image object info

befor.show()  # Display the edited image

