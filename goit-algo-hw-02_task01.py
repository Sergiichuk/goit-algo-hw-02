from queue import Queue
import time

requests_queue = Queue()


#глобальний лічильник для унікальних номерів заявок
request_id = 1

def generate_request():
    global request_id
    request = f"request-{request_id}"
    requests_queue.put(request)

    print(f"+ Нову заявку створено: {request}")
    request_id += 1

def process_request():
    if not requests_queue.empty():
        current = requests_queue.get()
        print(f"* Заявка обробляється: {current}")

#імітація процессу обробки
        time.sleep(1)
        print(f"v Заявку {current} оброблено .\n")
    else:
        print("! Черга порожня. Очікування нових заявок")

def main():
    print ("=Система обробки заявок=")
    while True:
        generate_request()
        process_request()

        # пауза між циклами для імітації часу
        time.sleep(1.5)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n Програма завершена користувачем.")




