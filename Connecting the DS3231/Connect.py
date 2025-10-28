from machine import Pin, I2C

# Création d'un objet I2C sur le canal 1, SDA = GPIO14, SCL = GPIO15
i2c = I2C(1, sda=Pin(14), scl=Pin(15))  # permet de communiquer avec les périphériques I2C

print("Scanning I2C bus...")
devices = i2c.scan()  # cherche tous les appareils connectés sur le bus I2C

# Vérifie si des appareils ont été trouvés
if len(devices) == 0:
    print("Aucun appareil trouver!")
else:
    print("Appareils I2C trouver:")
    # Boucle pour afficher l'adresse de chaque périphérique trouvé
    for d in devices:
        print(" - Adresse:", hex(d))