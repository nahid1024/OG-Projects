
from PIL import ImageFont, ImageDraw, Image  
import cv2  
import numpy as np  


f = open("names.txt","r")
names_list = f.read().split("\n")
#print(names_list)

f1 = open("coords.txt","r")
coordinates = f1.read().split("\n")

flag=True

for i in range(len(names_list)):

    date_of_completion="21 May 2022"
    name_to_print = names_list[i]
    message_to_say=f"This certificate is awarded to {name_to_print} for outstanding result and conduct in the \nArtificial Intelligence Course, it works as a testament to his competence and \nexcellent application of industry standards and method. \nThis certificate is awarded on {date_of_completion}."

    # Load image in OpenCV  
    image = cv2.imread("certifyTemp(Final2).png")  

    # Convert the image to RGB (OpenCV uses BGR)  
    cv2_im_rgb = cv2.cvtColor(image,cv2.COLOR_BGR2RGB)  

    # Pass the image to PIL  
    pil_im = Image.fromarray(cv2_im_rgb)  

    draw = ImageDraw.Draw(pil_im)  
    # use a truetype font  
    font = ImageFont.truetype("./fonts/GreatVibes-Regular.ttf", 72)      #You can change fonts from list given bottom
    font1 = ImageFont.truetype("./fonts/Poppins-Regular.ttf", 12) 

    # Draw the text 
    draw.text((int(coordinates[0]), int(coordinates[1])), name_to_print, font=font , fill='#0e3132')
    draw.text((int(coordinates[2]), int(coordinates[3])), message_to_say , font=font1, fill='black')
    
    # Get back the image to OpenCV  
    cv2_im_processed = cv2.cvtColor(np.array(pil_im), cv2.COLOR_RGB2BGR)  
    
    if flag:
        cv2.imshow('Certificate', cv2_im_processed) #Shows sample image
        flag=False
    path = ''
    cv2.imwrite('./output/'+name_to_print+'.png',cv2_im_processed)
    #os.startfile('output.png')
    cv2.waitKey(0)  

    cv2.destroyAllWindows()
    

'''
Other vareity of FONTS (Make sure you give proper path)

MLSJN.TTF
Lato-Black.ttf
MATURASC.TTF
OLDENGL.TTF
VIVALDII.TTF
copperplate gothic font.ttf


'''



