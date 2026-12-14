# The files in helix/ are checked in: superdemus' Handsome Vess with the surfer hairstyle, its hair graph and face mask fixed.
# The zip holds helix/ at its root: extracted into the game's folder, the Universal Snowdrop Modloader reads it from there
get_filename_component (mod "${CMAKE_CURRENT_SOURCE_DIR}" NAME)
get_filename_component (game_dir "${CMAKE_CURRENT_SOURCE_DIR}" DIRECTORY)
get_filename_component (game "${game_dir}" NAME)

set (out "${mods_dir}/${game}/${mod}")

file (GLOB_RECURSE game_files CONFIGURE_DEPENDS RELATIVE "${CMAKE_CURRENT_SOURCE_DIR}" "${CMAKE_CURRENT_SOURCE_DIR}/helix/*")
foreach (game_file ${game_files})
	configure_file ("${game_file}" "${out}/${game_file}" COPYONLY)
endforeach ()

configure_file (readme.txt "${out}/readme.txt" @ONLY NEWLINE_STYLE CRLF)
