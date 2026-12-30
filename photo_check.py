import cv2

face_finder = cv2.CascadeClassifier(
    cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
)


def check_photo(photo_path):
    photo = cv2.imread(photo_path)
    if photo is None:
        return "Photo not found."

    gray_photo = cv2.cvtColor(photo, cv2.COLOR_BGR2GRAY)
    photo_width = gray_photo.shape[1]

    faces = face_finder.detectMultiScale(gray_photo, 1.1, 5, minSize=(100, 100))
    if len(faces) == 0:
        return "No face found. Please look at the camera."
    if len(faces) > 1:
        return "More than one face found. Please take the photo alone."

    x, y, width, height = faces[0]
    if width / photo_width < 0.25:
        return "Too far. Please move closer."

    skin = gray_photo[y + height // 4 : y + height * 3 // 4, x + width // 4 : x + width * 3 // 4]
    skin = cv2.resize(skin, (200, 200))
    brightness = skin.mean()
    sharpness = cv2.Laplacian(skin, cv2.CV_64F).var()
    print("  brightness:", round(brightness), "| sharpness:", round(sharpness))

    if brightness < 50:
        return "Too dark. Please add more light."
    if brightness > 200:
        return "Too bright. Please move away from the light."
    if sharpness < 20:
        return "Not clear. Please face a light and hold still."
    return "Photo is good."


if __name__ == "__main__":
    for photo_name in ["good.jpg", "dark.jpg", "blurry.jpg", "far.jpg"]:
        print(photo_name, "->", check_photo(f"photos/{photo_name}"))