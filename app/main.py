import os
import time
import json
import asyncio
import threading
import paho.mqtt.client as mqtt
from fastapi import FastAPI
import uvicorn

from connect import connect_by_mqtt
from callback import on_connect, on_message


# --- MQTT 설정 ---
client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
client.on_connect = on_connect
client.on_message = on_message

connect_by_mqtt(client)


# --- FastAPI 앱 생성 ---
app = FastAPI(title="MQTT + FastAPI Server")

# 전역 상태 예시 (MQTT 데이터 저장용)
mqtt_data = {}


# --- FastAPI 라우트 정의 ---
@app.get("/")
def root():
    return {"message": "MQTT + FastAPI 서버가 실행 중입니다."}


@app.get("/status")
def get_status():
    """MQTT 연결 상태 확인용 엔드포인트"""
    return {
        "mqtt_connected": client.is_connected(),
        "data": mqtt_data
    }


@app.post("/publish")
def publish_message(topic: str, message: str):
    """MQTT 메시지 발행용 엔드포인트"""
    client.publish(topic, message)
    return {"result": "success", "topic": topic, "message": message}


# --- MQTT 루프를 별도 스레드에서 실행 ---
def mqtt_loop():
    client.loop_forever()


# --- 프로그램 시작점 ---
if __name__ == "__main__":
    # MQTT 루프 스레드 실행
    mqtt_thread = threading.Thread(target=mqtt_loop, daemon=True)
    mqtt_thread.start()

    # FastAPI 서버 실행
    uvicorn.run(app, host="0.0.0.0", port=8000)
