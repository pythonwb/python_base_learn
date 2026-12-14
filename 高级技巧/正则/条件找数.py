import re

text = 'Center Side Cap Crack Zonel(3.98mm) @Drop12,Center Side CapCrack Zonel(6.49mm) @Drop16,Housing Chip(1.98mm?)@Drop28,Center Side Cap Crack Zone6(6.82mm) @Drop32&Center Side Housing Crack Zone3(5.49mm) @Drop33,CenterSide Cap Crack Zone3(9.96mm)@Drop48,Housing ChipZone1(2.81mm)@Drop67,Sleeve Side Cap CrackZone1(15.24mm)@Drop71,Center Side Housing CrackZone8(5.82mm&5.18mm)@Drop82 &Center Side Cap CrackZone8(7.11mm)@Drop83,Center Side Cap Crack Zone4(5.95mm)'

result = [i for i in re.findall(r"\d\.\d+", text) if float(i) > 5][0]

print(result)
