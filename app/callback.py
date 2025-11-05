import serial
import json
import sys
import config as c

def on_connect(client, userdata, flags, reason_code, properties):
    if reason_code == 0:
        print("MQTT 브로커에 성공적으로 연결되었습니다!")
        client.subscribe(c.MQTT_COMMON_TOPIC)
        print(f"토픽 구독 시작: {c.MQTT_COMMON_TOPIC}")
    else:
        print(f"MQTT 브로커 연결 실패, 에러 코드: {reason_code}")
        if c.ser and c.ser.is_open:
            c.ser.close()
        sys.exit(1)

def on_message(client, userdata, msg):
    raw_payload = msg.payload.decode().strip()
    print(f"\n--- MQTT 메시지 수신 ---")
    print(f"토픽: {msg.topic}")
    print(f"원본 메시지: '{raw_payload}'")
    print(f"---------------------------\n")