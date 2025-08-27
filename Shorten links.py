from pystyle import *
import pyshorteners as short

print(Box.Lines('[+] Shorten links'))
Write.Print('[-] Shorten links \n ',Colors.purple_to_red, interval=0.1)
print(Box.Lines("<Program>"))



url = Write.Input('[-] write url for short : ',Colors.purple_to_red, interval=0.1)
sh =  short.Shortener()
Write.Print(sh.tinyurl.short(url),Colors.green,interval=0.3)
input('\n press any key to exit...')