import cv2
import os
from PIL import Image

os.chdir(r"C:\Users\Hiroki\Desktop\Open CV\Lesson 6\photos")
path = r"C:\Users\Hiroki\Desktop\Open CV\Lesson 6\photos"

mean_width = 0
mean_height = 0

number_of_images = len(os.listdir('.'))
print(number_of_images)

for file in os.listdir('.'):
    if file.endswith('.jpg') or file.endswith('.jpeg') or file.endswith('.png'):
        img = Image.open(os.path.join(path,file))
        width,height = img.size
        mean_width += width
        mean_height += height

mean_width = mean_width//number_of_images
mean_height //= number_of_images
print("mean_width =",mean_width)
print("mean_height =",mean_height)

for file in os.listdir('.'):
    if file.endswith('.jpg') or file.endswith('.jpeg') or file.endswith('.png'):
        img = Image.open(os.path.join(path,file))
        img_resized = img.resize((mean_width,mean_height))
        img_resized.save(file,'JPEG',quality = 100)
        print("image is resized")


def video_generator():
    video_name = "movie.avi"
    os.chdir(r"C:\Users\Hiroki\Desktop\Open CV\Lesson 6\photos")
    images = []
    for img in os.listdir('.'):
        images.append(img)
    frame = cv2.imread(os.path.join(".",images[0]))
    height,width,layer = frame.shape
    video = cv2.VideoWriter(video_name,0,1,(width,height))
    for image in images:
        video.write(cv2.imread(os.path.join(".",image)))
    cv2.destroyAllWindows()
    video.release()
video_generator()
cv2.destroyAllWindows()

