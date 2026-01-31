import serial

ser = serial.Serial("/dev/ttyUSB0", 9600, timeout = 1) #Change your port name COM... and your baudrate

def retrieveData():
    ser.write(b'V')
    data = ser.readline().decode('ascii')
    return data

while(True):
    uInput = input("Retrieve data? ")
    if uInput == 'V':
        print(retrieveData())
    else:
        ser.write(b'v')