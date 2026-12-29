# All 17 SoundWave plugins with the hardware-render UI (engines untouched, see hwui.h).
# cmake -B build -G Ninja -DCMAKE_BUILD_TYPE=Release && ninja -C build
cmake_minimum_required(VERSION 3.22)
project(SoundWaveHW VERSION 0.0.1)
set(ROOT ${CMAKE_CURRENT_SOURCE_DIR}/../..)
set(OUT ${CMAKE_CURRENT_SOURCE_DIR}/../out)
add_subdirectory(${ROOT}/JUCE juce)
juce_add_binary_data(SWFonts SOURCES ${ROOT}/fonts/Doto.ttf ${ROOT}/fonts/SpaceMono-Regular.ttf ${ROOT}/fonts/SpaceMono-Bold.ttf)

set(FORMATS VST3 Standalone)
if (APPLE)
  list(APPEND FORMATS AU)
endif()

function(hw_plugin NAME CODE SCRIPT)   # extra args (IS_SYNTH ...) go to juce_add_plugin
  if (NOT EXISTS ${CMAKE_CURRENT_SOURCE_DIR}/${NAME}HW.cpp)
    return()
  endif()
  juce_add_binary_data(${NAME}Data HEADER_NAME HWData.h NAMESPACE HWData
    SOURCES ${OUT}/${SCRIPT}_alu_hw.png ${OUT}/${SCRIPT}_alu_hw_down.png ${OUT}/${SCRIPT}_alu_hw_lit.png ${OUT}/${SCRIPT}_hw.json)
  juce_add_plugin(${NAME}HW ${ARGN}
    COMPANY_NAME "SoundWave" PLUGIN_MANUFACTURER_CODE Sndw PLUGIN_CODE ${CODE}
    PRODUCT_NAME "SW ${NAME} HW" FORMATS ${FORMATS} COPY_PLUGIN_AFTER_BUILD FALSE)
  target_sources(${NAME}HW PRIVATE ${NAME}HW.cpp)
  target_include_directories(${NAME}HW PRIVATE ${ROOT}/plugins ${CMAKE_CURRENT_SOURCE_DIR})
  target_compile_definitions(${NAME}HW PUBLIC JUCE_WEB_BROWSER=0 JUCE_USE_CURL=0 JUCE_VST3_CAN_REPLACE_VST2=0)
  target_link_libraries(${NAME}HW PRIVATE SWFonts ${NAME}Data juce::juce_audio_utils juce::juce_dsp
    PUBLIC juce::juce_recommended_config_flags)
  juce_add_console_app(${NAME}HWTest)   # headless screen test (hwtest.cpp)
  target_sources(${NAME}HWTest PRIVATE hwtest.cpp)
  target_link_libraries(${NAME}HWTest PRIVATE ${NAME}HW juce::juce_audio_utils)
  set_target_properties(${NAME}HWTest PROPERTIES EXCLUDE_FROM_ALL TRUE)
endfunction()

hw_plugin(Prism   PrHW prism3)
hw_plugin(Squeeze SqHW squeeze3)
hw_plugin(Glow    GlHW glow3)
hw_plugin(Flux    FlHW flux3)
hw_plugin(Wall    WaHW wall3)
hw_plugin(Gate    GaHW gate3)
hw_plugin(Space   SpHW space3)
hw_plugin(Echo    EcHW echo3)
hw_plugin(Swirl   SwHW swirl3)
hw_plugin(Jet     JeHW jet3)
hw_plugin(Orbit   OrHW orbit3)
hw_plugin(Sway    SyHW sway3)
hw_plugin(Room    RoHW room3)
hw_plugin(Crush   CrHW crush3)
hw_plugin(Tune    TuHW tune3)
hw_plugin(Tide    TiHW tide3 IS_SYNTH TRUE NEEDS_MIDI_INPUT TRUE)
hw_plugin(Pulse   PuHW pulse3 IS_SYNTH TRUE NEEDS_MIDI_INPUT TRUE)
