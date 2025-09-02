from pyqrcode import create
import subprocess as cmd

print(r'''
··············································································
:  ___  ____     ____ ___  ____  _____    ____ ____  _____    _  _____ _____ :
: / _ \|  _ \   / ___/ _ \|  _ \| ____|  / ___|  _ \| ____|  / \|_   _| ____|:
:| | | | |_) | | |  | | | | | | |  _|   | |   | |_) |  _|   / _ \ | | |  _|  :
:| |_| |  _ <  | |__| |_| | |_| | |___  | |___|  _ <| |___ / ___ \| | | |___ :
: \__\_\_| \_\  \____\___/|____/|_____|  \____|_| \_\_____/_/   \_\_| |_____|:
··············································································


''')
format_list = ["png", "svg", "eps"]
count = 1
while True:
    while True:
        url = input("Enter url to generate qr code: ")
        if url=="":
            print("lütfen urlyi boş bırakmayınız")
        else:
            format = input("Enter a format |PNG, SVG, EPS|: ").lower().strip()
            scale = input("Enter scale: ")
            if scale=="" or int(scale)>50:
                scale=5
            output = input("Enter output: ").replace("\\","/").strip('"')
            if output=="":
                output="C:/Users/diren/Desktop"
            if format in format_list:
                
                if format=="png":
                    create(url).png(f"{output}/Barcode {count}.png", scale=int(scale))                
                elif format=="svg":
                    create(url).svg(f"{output}/Barcode {count}.svg", scale=int(scale))     
                elif format=="eps":
                    create(url).eps(f"{output}/Barcode {count}.eps", scale=int(scale))
                break
            else:
                create(url).png(f"{output}/Barcode {count}.png", scale=int(scale))
                break
    cevap = input("Tekrar oluşturmak ister misiniz? (Y/n): ").lower()
    print("\n")
    if cevap=="n":
        break
    else:
        count+=1
print(r'''
 ____  _   _  ____ ____ _____ ____  
/ ___|| | | |/ ___/ ___| ____/ ___| 
\___ \| | | | |  | |   |  _| \___ \ 
 ___) | |_| | |__| |___| |___ ___) |
|____/ \___/ \____\____|_____|____/ 

    ''')

cmd.call("pause", shell=True)




