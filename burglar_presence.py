
import cv2
from pathlib import Path

cwd = Path(__file__).parent
store_path = cwd / "burglar_images"

store_path.mkdir(exist_ok=True)

v_path = cwd / "burglary.mp4"
cap = cv2.VideoCapture(str(v_path)) #0 To capture real time camera feed

frames = []

gap = 5 #frames to skip, meaning every 5th frame will be used for comparision
count = 0

while True:
    ret, frame = cap.read() #Value being returned and frame that is being returned

    if not ret:
        break #If no frame is returned, break the loop, i.e. if there is no camera connected or if there is an error in capturing the frame
    
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY) #converting the frames to black and white
    frames.append(gray)

    if len(frames) > gap + 1:
        frames.pop(0)

    cv2.putText(frame, f"Frame Count: {count}", (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2) 
    #putting text on the frame, (10, 30) is the location of text being placed, 1 is the font size, (0, 255, 0) is the color of the text in BGR format, 2 is the thickness of the text

    cv2.imshow("Camera Feed", frame) #To display the camera feed

    if len(frames) > gap:
        diff = cv2.absdiff(frames[0], frames[-1])
        _, thresh = cv2.threshold(diff, 30, 255, cv2.THRESH_BINARY) #selecting frames that are atleast 30 shades brighter than each other and converting them to white
        cv2.imshow("Thresholded", thresh) 

        contours, hierarchy = cv2.findContours(thresh, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        # cv2.RETR_EXTERNAL retrieves only the extreme outer contours
        # cv2.CHAIN_APPROX_SIMPLE compresses horizontal, vertical, and diagonal segments and leaves only their end points
        print(contours)
        
        for c in contours:
            if cv2.contourArea(c) < 1200:
                continue #skip the smaller contours
            
            x, y, w, h = cv2.boundingRect(c) #return x, y coordinates and width and height of the bounding rectangle
            cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 0), 2) #draw a rectangle around the contour

        motion = any(cv2.contourArea(c) > 1200 for c in contours)  

        if motion:
            cv2.putText(frame, "Burglar Alert", (50, 50), cv2.FONT_HERSHEY_SIMPLEX, 2, (0, 0, 255), 3)
            print("Motion Detected!")

            image_path = store_path / f"burglar_{count}.jpg"
            cv2.imwrite(image_path, frame) #saving the frame in which motion is detected
            
        cv2.imshow("Motion Detection", frame) #To display the frame with the alert message       

        count += 1 #incrementing the frame count
    
        key = cv2.waitKey(1) & 0xFF #To wait for 1 millisecond for a key press
        if key == 27:
            break #if escape key is pressed, break the loop

cap.release() #Releasing the camera
cv2.destroyAllWindows() #Closing all the windows