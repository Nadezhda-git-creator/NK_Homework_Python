from smartphone import Smartphone

catalog = [
    Smartphone("Samsung", "A52", "+79223456789"),
    Smartphone("Honor", "600", "+79156789342"),
    Smartphone("Apple iPhone", "17 Pro", "+79456732120"),
    Smartphone("HUAWEI", "nova 15", "+79654327572"),
    Smartphone("Apple iPhone", "18 Pro Max", "+79218750821"),
]

for smartphone in catalog:
    print(f"{smartphone.brand} - {smartphone.model}. {smartphone.number}.")
