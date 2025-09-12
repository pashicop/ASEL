import datetime
from csv import excel
from time import sleep

import requests
import json
import matplotlib.pyplot as plt
import plotext as pt
import paho.mqtt.client as mqtt
import numpy as np
import random


broker = 'localhost'
port = 1883
topic = 'test/topic'
username = 'asel2'
password = 'asel2'

jam_host_on = "http://10.1.6.48/update?output=4&state=1"
jam_host_off = "http://10.1.6.48/update?output=4&state=0"
# url = "http://192.168.2.12/APP/api/"
url = "http://10.1.4.64/APP/api/"
info = {"a": "info"}
status = {"a": "stat"}
hist = {"a": "hist"}
hist_chart = {"a": "chart"}
get_wl = {"a": "white_get"}
# out1_mode = {"a": "out1_mode", "mode": 0}
# out1_state = {"a": "out1_state", "mode": 0}
# out2_mode = {"a": "out2_mode", "mode": 0}


def set_mode(out_number=1, mode=0):
    out_mode = dict()
    out_mode["a"] = "out2_mode" if out_number == 2 else "out1_mode"
    out_mode["mode"] = mode
    return out_mode


def set_state(state=0):
    out1_state = {"a": "out1_state", "mode": state}
    return out1_state


def set_add_freq(freq: int):
    out_freq = {"a": "white_add", "freq": freq}
    return out_freq


def set_del_freq(freq: int):
    out_freq = {"a": "white_del", "freq": freq}
    return out_freq


def jamming(set=False):
    if set:
        r_jam_on = requests.get(jam_host_on)
        if r_jam_on and r_jam_on.status_code == 200:
            print('Подавление включено')
            sleep(3)
            r_jam_off = requests.get(jam_host_off)
            if r_jam_off:
                print("Подавление выключено")
    else:
        pass


def on_connect(sub_client, userdata, flags, rc, properties):
    print("подключение")
    if rc == 0:
        print("Подключился к брокеру")
    else:
        print(f'Ошибка подключения к брокеру - {rc}')


def main():
    while True:
        response = False
        print('-----------------------------')
        print('1: Информация')
        print('2: Статус')
        print('3: Построить гистограмму')
        print('4: Установить режим работы выхода 1')
        print('5: Установить состояние выхода 1')
        print('6: Установить режим работы выхода 2')
        print('7: Получить белый список')
        print('8: Добавить частоту в белый список (МГц)')
        print('9: Удалить частоту из белого списка (МГц)')
        print('0: Выход')
        command = input('Введите команду: ')
        if command == '1':
            response = requests.post(url, json=info)
            if response:
                print(f'Ответ: {response.status_code}')
                if response.text:
                    print(f'Текст: {json.dumps(json.loads(response.text), indent=4)}')
        elif command == '2':
            response = requests.post(url, json=status)
            if response:
                print(f'Ответ: {response.status_code}')
                if response.text:
                    print(f'Текст: {json.dumps(json.loads(response.text), indent=4)}')
        elif command == '3':
            response = requests.post(url, json=hist)
            # bars = np.linspace(300, 6000, 424)
            # np.random.normal(0, 20, 1000)
            data = list(json.loads(response.text)['hist_val'])
            response = requests.post(url, json=hist_chart)
            bars = list(json.loads(response.text)
                        ['labels'])
            plt.bar(bars, data, width=100)
            plt.xlabel('Частота')
            plt.ylabel('Уровень')
            plt.title('Сигналы')
            plt.show()
            # print(len(data))
            pt.bar(bars, data)
            pt.show()
        elif command == '4':
            while True:
                print('-----------------------------')
                print('0 - выключен')
                print('1 - автоматический')
                print('2 - вручную')
                print('3 - выйти в предыдущее меню')
                inp_mode = input('Выберите режим: ')
                if inp_mode == '0' or inp_mode == '1' or inp_mode == '2':
                    out1_mode = set_mode(1, int(inp_mode))
                    print('-----------------------------')
                    print(out1_mode)
                    response = requests.post(url, json=out1_mode)
                    if response:
                        print(f'Ответ: {response.status_code}')
                        if response.text:
                            print(f'Текст: {json.dumps(json.loads(response.text), indent=4)}')
                    break
                elif inp_mode == '3':
                    break
                else:
                    print('!!!!!!!!!!!!!!!!!!!!!!!!!!!!')
                    print('Введите правильный параметр!')
                    continue
        elif command == '5':
            while True:
                print('-----------------------------')
                print('0 - выключить')
                print('1 - включить')
                print('2 - выйти в предыдущее меню')
                inp_mode = input('Выберите состояние: ')
                if inp_mode == '0' or inp_mode == '1':
                    out1_state = set_state(int(inp_mode))
                    print('-----------------------------')
                    print(out1_state)
                    response = requests.post(url, json=out1_state)
                    if response:
                        print(f'Ответ: {response.status_code}')
                        if response.text:
                            print(f'Текст: {json.dumps(json.loads(response.text), indent=4)}')
                    break
                elif inp_mode == '2':
                    break
                else:
                    print('!!!!!!!!!!!!!!!!!!!!!!!!!!!!')
                    print('Введите правильный параметр!')
                    continue
        elif command == '6':
            while True:
                print('-----------------------------')
                print('0 - выключен')
                print('1 - включен')
                print('2 - выйти в предыдущее меню')
                inp_mode = input('Выберите режим: ')
                if inp_mode == '0' or inp_mode == '1':
                    out2_mode = set_mode(2, int(inp_mode))
                    print('-----------------------------')
                    print(out2_mode)
                    response = requests.post(url, json=out2_mode)
                    if response:
                        print(f'Ответ: {response.status_code}')
                        if response.text:
                            print(f'Текст: {json.dumps(json.loads(response.text), indent=4)}')
                    break
                elif inp_mode == '2':
                    break
                else:
                    print('!!!!!!!!!!!!!!!!!!!!!!!!!!!!')
                    print('Введите правильный параметр!')
                    continue
        elif command == '7':
            response = requests.post(url, json=get_wl)
            if response:
                print(f'Ответ: {response.status_code}')
                if response.text:
                    print(f'Текст: {json.dumps(json.loads(response.text), indent=4)}')
        elif command == '8':
            while True:
                inp_freq = input('Введите частоту: ')
                try:
                    if 900 <= int(inp_freq) <= 6300:
                        add_wl_freq = set_add_freq(int(inp_freq))
                        response = requests.post(url, json=add_wl_freq)
                        if response:
                            print(f'Ответ: {response.status_code}')
                            if response.text:
                                print(f'Текст: {json.dumps(json.loads(response.text), indent=4)}')
                        print(f'Частота {inp_freq} МГц добавлена')
                        break
                    else:
                        print('!!!!!!!!!!!!!!!!!!!!!!!!!!')
                        print('Введите правильный параметр от 900 до 6300 МГц!')
                        continue
                except Exception as e:
                    print(e)
                    print('!!!!!!!!!!!!!!!!!!!!!!!!!!')
                    print('Введите правильный параметр от 900 до 6300 МГц!')
        elif command == '9':
            response = requests.post(url, json=get_wl)
            if response and response.status_code == 200:
                wl = json.loads(response.text)["white_list"]
                if wl:
                    while True:
                        print('-----------------------------')
                        print('0 - выйти в предыдущее меню')
                        print("Выберите из списка частоту для удаления:")
                        print('\n'.join(map(str, wl)))
                        inp_freq = input('Введите частоту (0 для выхода в предыдущее меню): ')
                        try:
                            if inp_freq == '0':
                                break
                            if int(inp_freq) in wl:
                                del_wl_freq = set_del_freq(int(inp_freq))
                                response = requests.post(url, json=del_wl_freq)
                                if response:
                                    print(f'Ответ: {response.status_code}')
                                    if response.text:
                                        print(f'Текст: {json.dumps(json.loads(response.text), indent=4)}')
                                print(f'Частота {inp_freq} МГц удалена')
                                break
                            else:
                                continue
                        except Exception as e:
                            print(e)
                            print('!!!!!!!!!!!!!!!!!!!!!!!!')
        elif command == '10':
            response = requests.post(url, json=hist_chart)
            bars = list(json.loads(response.text)
                        ['labels'])
            for i in range(100):
                response = requests.post(url, json=hist)
                data = list(json.loads(response.text)['hist_val'])
                pt.clt()
                pt.cld()
                pt.bar(bars, data)
                pt.sleep(1)
                pt.show()
        elif command == '11':
            i = 0
            while True:
                try:
                    mqttc = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2, client_id="aSel",
                                        clean_session=True)
                    mqttc.username_pw_set(username, password)
                    mqttc.on_connect = on_connect
                    mqttc.connect(broker, port)
                    topic_drone = "test/drone"
                    response = requests.post(url, timeout=1, json=status)
                    if response:
                        if response.status_code != 200:
                            print(f'Ответ: {response.status_code}')
                        if response.text:
                            # print(f'Текст: {json.dumps(json.loads(response.text), indent=4)}')
                            # print(json.loads(response.text))
                            test = False
                            if test:
                                test_drones = []
                                for i in range(random.randint(2, 5)):
                                    test_drones.append({
                                        "type": random.choice(["DJI", "Autel", "FPV", "Неизвестно"]),
                                        "freq": random.randint(400,6000),
                                        "rssi": random.randint(1500, 3000),
                                        "time": random.randint (1000, 30000),
                                        "cnt": random.randint(1, 30)})
                                r_status = {"drone_alarm": 1, "temp": 54, "power": 29.6, "uptime": 29350, "wlcnt": 0,
                                            "out1": 1, "drone_list": test_drones}
                                try:
                                    mqttc.publish(topic_drone, json.dumps(r_status))
                                    print(f'{datetime.datetime.now()} - Отправил инфо')
                                except Exception as e:
                                    print(e)
                            else:
                                r_status: dict = json.loads(response.text)
                                alarm = r_status.get('drone_alarm')
                                if alarm is not None:
                                    if alarm == 0:
                                        i += 1
                                        if i == 20:
                                            i = 0
                                            print(alarm)
                                        else:
                                            print(alarm, end=" ")
                                    elif alarm == 1:
                                        i = 0
                                        print('\nДрон обнаружен!!')
                                        drones = r_status.get('drone_list')
                                        for drone in drones:
                                            print(drone)
                                        # Нужно поставить параметр в True, чтобы jamming отработал
                                        jamming()
                                        try:
                                            mqttc.publish(topic_drone, json.dumps(r_status))
                                            # mqttc.disconnect()
                                        except Exception as e:
                                            print(e)
                                    else:
                                        print(f'Неизвестная опасность - {alarm}')
                except requests.exceptions.Timeout:
                    print("Время запроса вышло. Проверьте соединение...")
                except requests.exceptions.RequestException as e:
                    print(e)
                except Exception as e:
                    print(e)
                sleep(10)
        elif command == '0':
            break
        else:
            continue
        # if response:
        #     print(f'Ответ: {response.status_code}')
        #     if response.text:
        #         print(f'Текст: {json.dumps(json.loads(response.text), indent=4)}')


if __name__ == "__main__":
    print('Программа работы с aSel')
    main()
