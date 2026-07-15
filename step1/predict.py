import requests
import io
from fastapi import HTTPException
from config import config


async def get_prediction(images_bytes: bytes):
    try:
        print('Roboflow')
        url = config.ROBOFLOW_URL
        files = {
            'file': ('image.jpg', io.BytesIO(images_bytes), 'image/jpg')
        }
        response = requests.post(url, files=files)
        print(response.text)

        if response.status_code != 200:
            raise HTTPException(status_code=500, detail='Error server')

        return {"inference_id": response.json()['inference_id'],
                        "time": response.json()['time'],
                        "class": response.json()['predictions'][0]['class'],
                        "confidence": response.json()['predictions'][0]['confidence'] * 100}

    except Exception as e:
        raise HTTPException(status_code=500, detail=f'Error, {e}')