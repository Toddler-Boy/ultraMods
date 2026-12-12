# The presets in helix/ are checked in, written by room_to_breathe.py from the game's vanilla ones.
# The zip holds helix/ at its root: extracted into the game's folder, the Universal Snowdrop Modloader reads it from there
get_filename_component (mod "${CMAKE_CURRENT_SOURCE_DIR}" NAME)
get_filename_component (game_dir "${CMAKE_CURRENT_SOURCE_DIR}" DIRECTORY)
get_filename_component (game "${game_dir}" NAME)

set (out "${mods_dir}/${game}/${mod}")

file (GLOB_RECURSE presets CONFIGURE_DEPENDS RELATIVE "${CMAKE_CURRENT_SOURCE_DIR}" "${CMAKE_CURRENT_SOURCE_DIR}/helix/*.mcamerapreset")
foreach (preset ${presets})
	configure_file ("${preset}" "${out}/${preset}" COPYONLY)
endforeach ()

configure_file (readme.txt "${out}/readme.txt" @ONLY NEWLINE_STYLE CRLF)
configure_file (${CMAKE_SOURCE_DIR}/LICENSE "${out}/LICENSE.txt" @ONLY NEWLINE_STYLE CRLF)
