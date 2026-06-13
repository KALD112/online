from pypresence import Presence
from time import sleep
from datetime import datetime

CLIENT_ID = "1515292469007355955"


def connect_discord():
    for pipe_num in range(10):
        try:
            rpc = Presence(CLIENT_ID, pipe=pipe_num)
            rpc.connect()
            print(f"تم الاتصال بـ Discord عبر القناة {pipe_num}")
            return rpc
        except Exception:
            pass
    return None


def update_rpc():
    rpc = connect_discord()
    if rpc is None:
        print("فشل الاتصال: تأكد من تشغيل أحد برامج Discord (Stable, Canary, PTB, Lightcord)")
        
    start_time = int(datetime.now().timestamp())

    while True:
        if rpc is None:
            rpc = connect_discord()
            if rpc is None:
                sleep(15)
                continue

        try:
            rpc.update(
                state="Who's Next ?",
                details="5no",
                start=start_time,
                large_image="1234444",
                large_text="! 𝙺𝚜𝚘𝟽 Player",
                buttons=[{"label": "My Home", "url": "https://KALD112.github.io/066/"}]
            )
        except Exception:
            rpc = None
            print("انقطع الاتصال، جاري محاولة إعادة الاتصال...")
        
        sleep(15)

if __name__ == "__main__":
    update_rpc()