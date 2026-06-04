# ----frame analyzer script ----

# Definning the size of each part in bytes (constants)
PREAMBLE = 7 
SFD = 1
DEST_MAC = 6 
SRC_MAC = 6 
TYPE_FIELD = 2
FCS_TRAILER = 4

# Calculating The Ethernet Header size (The standard is 14 Bytes )
ethernet_header = DEST_MAC + SRC_MAC + TYPE_FIELD

# Calculating the total Frame Overhead ( Header + Trailer = 18 Bytes)
frame_overhead = ethernet_header + FCS_TRAILER

# Outputting the results to the terminal 
print("---Ethernet Frame Analysis ---")
print(f"1. Ethernet Frame Header size (Layer2): {ethernet_header} bytes")
print(f"2. Trailer (FCS) size : {FCS_TRAILER} bytes")
print(f"3. Total Overhead size (Header + Trailer ): {frame_overhead} bytes")
print("------------------------------------------------------")
print(" Note: Preamble & SFD are for physical Synchronization. ")

