#include "Common.h"
#undef SW_ENTRY
#define SW_ENTRY(x)
#include "Room.cpp"
#include "hwui.h"
#include "HWData.h"
using namespace hwui;
static std::unique_ptr<juce::FileChooser> chooser;
static void loadIR(SWEffect& p)
{
    chooser = std::make_unique<juce::FileChooser>("Load impulse response", juce::File(), "*.wav;*.aif;*.aiff;*.flac");
    chooser->launchAsync(juce::FileBrowserComponent::openMode | juce::FileBrowserComponent::canSelectFiles, [&p](const juce::FileChooser& fc)
    { if (auto f = fc.getResult(); f.existsAsFile()) { dynamic_cast<LoadsFile&>(p).loadImpulseFile(f); setReal(p, "space", 3); } });
}
HW_ENTRY(Room, room3, Spec {
    { { "", "space", { -120, -40, 40, 120 } }, { "PRE", "pre" }, { "LOW CUT", "lowcut" }, { "HIGH CUT", "highcut" }, { "MIX", "mix" } },
    { { "LOAD IR", loadIR, {} } },
    { { "HALL  2.4 S", [](SWEffect& p) { const char* n[] { "SMALL ROOM", "HALL", "PLATE", "CUSTOM IR" }; return juce::String(n[juce::jlimit(0, 3, p.geti("space"))]); } } } })
