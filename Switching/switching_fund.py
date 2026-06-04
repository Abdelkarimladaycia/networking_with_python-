from scapy.all import Ether, sendp

# create frame ether  for brodcast 

frame = Ether(dst="FF:FF:FF:FF:FF:FF", src="00:11:22:33:44:55")

print("--(Ethernet Frame--") 				
frame.show()

print(f"\n volume of frame : {len(frame)} byte")
