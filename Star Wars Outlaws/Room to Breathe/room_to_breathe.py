# Writes the mod's presets: the game's vanilla .mcamerapreset files with only myDistance changed.
# Usage: room_to_breathe.py <folder with the vanilla presets> [<output folder>]
# The vanilla files are in the game's data (helix/game system data/juice/camera/presets), unpacked with a Snowdrop extractor.
import os
import re
import sys

OFFSET = 1.0

# preset file -> vanilla distance it starts from (indoor presets start from their outdoor twin)
BASE = {'default': 3.5, 'defaultindoor': 3.5, 'crouch': 3.2, 'crouchindoor': 3.2, 'concealement_low': 3.2,
		'combat': 2.8, 'combatindoor': 2.8, 'crouchcombat': 2.8, 'crouchcombatindoor': 2.8,
		'hipaim': 2.5, 'heavyweaponhipaim': 1.5, 'riflehipaim': 1.3,
		'crouchhipaim': 3.0, 'crouchhipaimindoor': 3.0, 'crouchhipaim_concealed': 3.0, 'melee': 2.0,
		'gadgetselection': 3.1, 'crouchgadgetselection': 2.8, 'moduleselection': 2.2, 'crouchmoduleselection': 3.0,
		'throwablehold': 3.5, 'throwableholdindoor': 3.5, 'crouchthrowablehold': 3.9, 'crouchthrowableholdindoor': 3.9,
		'luminrodhold': 3.5, 'luminrodholdindoor': 3.5, 'crouchluminrodhold': 3.9, 'crouchluminrodholdindoor': 3.9,
		'petmodeactive': 2.6, 'petmodeactiveindoor': 2.6,
		'climbing': 4.6, 'ladder': 2.2, 'rappel': 4.0, 'grapple': 3.0, 'powerslide': 3.0, 'forcedslide': 2.5,
		'safezone': 2.0, 'safezoneindoor': 2.0, 'trailblazerinterior': 2.0}

source = sys.argv[1]
target = sys.argv[2] if len(sys.argv) > 2 else os.path.join(os.path.dirname(os.path.abspath(__file__)), 'helix', 'game system data', 'juice', 'camera', 'presets')
os.makedirs(target, exist_ok=True)

for name, base in BASE.items():
	raw = open(os.path.join(source, name + '.mcamerapreset'), 'rb').read()
	new = round(base + OFFSET, 3)
	value = ('%g' % new) if '.' in ('%g' % new) else '%g.0' % new
	out, count = re.subn(rb'(\n\s*myDistance\s+)[-\d.]+', lambda m: m.group(1) + value.encode(), raw, count=1)
	assert count == 1, name
	open(os.path.join(target, name + '.mcamerapreset'), 'wb').write(out)
	old = re.search(rb'myDistance\s+([-\d.]+)', raw).group(1).decode()
	print(f'{name:28} {old:>5} -> {value}')
