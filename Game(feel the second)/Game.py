from machine import Pin, I2C
import time

# Configuration de I2C pour RTC
i2c = I2C(1, sda=Pin(14), scl=Pin(15))
rtc_addr = 0x68

# Fonction de conversion BCD en décimal
def bcd_to_dec(bcd):
    return (bcd >> 4) * 10 + (bcd & 0x0F)

# Récupération des secondes depuis RTC
def get_seconds():
    data = i2c.readfrom_mem(rtc_addr, 0x00, 1)
    return bcd_to_dec(data[0])

# Configuration du bouton GP10-SW1
button = Pin(10, Pin.IN, Pin.PULL_DOWN)

# Ouvrir le fichier pour le journal
log = open("log.txt", "a")

# La fonction du jeu lui-même
def gameStart():
    try:
        print("\nHello welcome to game feel the second\n")
        print("Rule:You need to press the button when you feel that exactly 5 seconds have passed.\n")
        print("Pres Button GP10 on Pico when you will be ready")
        while button.value() == 0:
            time.sleep(0.001)
        while button.value() == 1:
            time.sleep(0.001)
        start = get_seconds()
        start = get_seconds()
        print("----------------------------------LETS BEGIN----------------------------------\n")
        print("Count in your mind til 5s and press again GP10 button to stop\n\n")
        print("----------------------------------RESULTS----------------------------------")

        # Attendez le deuxième clic
        while button.value() == 0:
            time.sleep(0.001)
        end = get_seconds()
        while button.value() == 1:
            time.sleep(0.001)

        diff = (end - start) % 60
        print(f"You clicked through {diff} second(s)")
        log.write(f"Perceived time: {diff} second(s)\n")
        log.flush()

        # Attendez que le bouton soit relâché
        while button.value() == 1:
            time.sleep(0.001)

    except KeyboardInterrupt:
        print("\nThe game has been stopped")

# Menu principal
while True:
    print("\nChoose an option:")
    print("1 - Start the game")
    print("2 - Exit")

    choice = input("Enter your choice: ").strip()
    
    if choice == "1":
        gameStart()
    elif choice == "2":
        print("Goodbye!")
        break
    else:
        print("Invalid choice. Try again.")

log.close()
