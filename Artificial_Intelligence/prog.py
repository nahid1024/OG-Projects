import time
from colorama import Fore

def progress_bar(current, total, bar_length=50):

    fraction = current / total

    arrow = int(fraction * bar_length - 1) * '=' + '>'
    padding = int(bar_length - len(arrow)) * ' '

    #ending = '\n' if current == total else '\r'
    try:
        if current == total:
            ending='\n'
            text_color=Fore.GREEN
        else:
            ending='\r'
            text_color=Fore.BLUE
    except:
        text_color=Fore.RED

    out=f'{text_color} Progress: [{arrow}{padding}] {int(fraction*100)}%'
    print(out, end=ending)

for i in range(60):
    time.sleep(.1)
    progress_bar(i+1,60)
