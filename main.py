import time
import paho.mqtt.client as mqtt

NIM = "2410010241"
BROKER = "broker.hivemq.com"
PORT = 1883

TOPIC_SUHU = f"iot/{NIM}/sensor/suhu"
TOPIC_RELAY = f"iot/{NIM}/aktuator/relay"
TOPIC_PWM = f"iot/{NIM}/aktuator/pwm"


def on_connect(client, userdata, flags, reason_code, properties=None):
    print("Terhubung ke broker MQTT:", BROKER)
    client.subscribe(TOPIC_RELAY)
    client.subscribe(TOPIC_PWM)
    print("Mendengarkan topik:", TOPIC_RELAY, "dan", TOPIC_PWM)


def on_message(client, userdata, msg):
    print(f"[DARI DASHBOARD] {msg.topic} -> {msg.payload.decode()}")


try:
    client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
except AttributeError:
    client = mqtt.Client()

client.on_connect = on_connect
client.on_message = on_message
client.connect(BROKER, PORT, keepalive=60)
client.loop_start()

try:
    suhu_uji = [27.5, 28.4, 29.2, 30.1, 29.0, 28.0]
    idx = 0
    while True:
        nilai = suhu_uji[idx % len(suhu_uji)]
        client.publish(TOPIC_SUHU, str(nilai))
        print(f"[KIRIM SUHU] {TOPIC_SUHU} -> {nilai} °C")
        idx += 1
        time.sleep(3)
except KeyboardInterrupt:
    print("\nSimulasi dihentikan.")
finally:
    client.loop_stop()
    client.disconnect()