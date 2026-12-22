cmake_minimum_required(VERSION 3.22)
project(EchoHW VERSION 0.0.1)
set(ROOT ${CMAKE_CURRENT_SOURCE_DIR}/../..)
add_subdirectory(${ROOT}/JUCE juce)

juce_add_binary_data(SWFonts SOURCES ${ROOT}/fonts/Doto.ttf ${ROOT}/fonts/SpaceMono-Regular.ttf ${ROOT}/fonts/SpaceMono-Bold.ttf)
juce_add_binary_data(HWImages HEADER_NAME HWImages.h NAMESPACE HWImages
  SOURCES ${CMAKE_CURRENT_SOURCE_DIR}/../out/echo_layer_bg.png ${CMAKE_CURRENT_SOURCE_DIR}/../out/echo_layer_pressed.png ${CMAKE_CURRENT_SOURCE_DIR}/../out/echo_layer_lit.png)

set(FORMATS VST3 Standalone)
if (APPLE)
  list(APPEND FORMATS AU)
endif()

juce_add_plugin(EchoHW
  COMPANY_NAME "SoundWave" PLUGIN_MANUFACTURER_CODE Sndw PLUGIN_CODE EcHW
  PRODUCT_NAME "SW Echo HW" IS_SYNTH FALSE NEEDS_MIDI_INPUT FALSE
  FORMATS ${FORMATS} COPY_PLUGIN_AFTER_BUILD FALSE)
target_sources(EchoHW PRIVATE EchoHW.cpp)
target_include_directories(EchoHW PRIVATE ${ROOT}/plugins)
target_compile_definitions(EchoHW PUBLIC JUCE_WEB_BROWSER=0 JUCE_USE_CURL=0 JUCE_VST3_CAN_REPLACE_VST2=0)
target_link_libraries(EchoHW PRIVATE SWFonts HWImages juce::juce_audio_utils juce::juce_dsp
  PUBLIC juce::juce_recommended_config_flags)
