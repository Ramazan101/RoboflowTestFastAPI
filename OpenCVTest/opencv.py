from inference_sdk import InferenceHTTPClient
import cv2
from dotenv import load_dotenv
import os
MODEL_ID = 'ramazans-workspace-iklww/transport-for-testing-1-yolo26s-t1'
API_KEY = "egvFpu7ghgf1oDZ5DMYM"

load_dotenv()
cap = cv2.VideoCapture("images (7).jpg")
client = InferenceHTTPClient(
    api_url = "https://serverless.roboflow.com",
    api_key = API_KEY
)

while True:
    red, frame = cap.read()
    if not red:
        print('ret not found')
        break

    tank = 0
    ship = 0
    result = client.infer(frame, model_id=MODEL_ID)
    for i in result.get('predictions', []):
        x = i['x']
        y = i['y']
        width = i['width']
        height = i['height']
        confidence = i['confidence']
        class_name = i['class']

        x1 = int(x - width / 2)
        y1 = int(y - height / 2)
        x2 = int(x + width / 2)
        y2 = int(y + height / 2)

        if class_name.lower() == 'ship':
            ship += 1
            color = (0, 0, 255)
        elif class_name.lower() == 'tank':
            tank += 1
            color = (255, 0, 0)

        else:
            color = (0, 255, 0)

        cv2.rectangle(frame, (x1, y1), (x2, y2), color, 2)
        cv2.putText(frame, f'{class_name} {round(confidence, 2)*100}%', (x1, y1-15),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.5, color, 2)

    cv2.putText(frame, f'ship count: {ship}', (20, 40), cv2.FONT_ITALIC, 0.5, (255, 0, 0), 2)

    cv2.putText(frame, f'tank count: {tank}',(20, 80), cv2.FONT_ITALIC, 0.5, (0, 0, 255), 2)


    frame = cv2.resize(frame, (600, 500))
    cv2.imshow('Detection transport', frame)

    if cv2.waitKey(0)& 0xFF == 27:
        break



cap.release()
cv2.destroyAllWindows()