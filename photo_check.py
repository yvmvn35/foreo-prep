import cv2

face_finder = cv2.CascadeClassifier(
    cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
)

photo_names = ["good.jpg", "dark.jpg", "blurry.jpg"]

for photo_name in photo_names:
    photo = cv2.imread(f"photos/{photo_name}")
    gray_photo = cv2.cvtColor(photo, cv2.COLOR_BGR2GRAY)

    faces = face_finder.detectMultiScale(gray_photo, 1.1, 5, minSize=(100, 100))
    if len(faces) == 0:
        print(photo_name, "| no face found")
        continue

    x, y, width, height = faces[0]
    skin = gray_photo[y + height // 4 : y + height * 3 // 4, x + width // 4 : x + width * 3 // 4]

    brightness = skin.mean()
    sharpness = cv2.Laplacian(skin, cv2.CV_64F).var()

    if brightness < 90:
        message = "Too dark. Please add more light."
    elif sharpness < 60:
        message = "Blurry. Please hold still."
    elif brightness > 200:
        message = "Too bright. Please move away from the light."    
    else:
        message = "Photo is good."

    print(photo_name, "|", message)