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
// the decay screen scrolls the output level (dB) right to left: the reverb tail is visible after each hit
static void history(juce::Graphics& g, Ctx& c)
{
    const auto G = gridOf(c, "seg"); if (G.cols == 0) return;
    static std::vector<float> h; static double last = 0;   // ponytail: one shared history per process, per-editor state if several ROOMs open
    if (h.size() != (size_t) G.cols) h.assign((size_t) G.cols, -90);
    if (c.t - last > 0.06) { last = c.t; h.erase(h.begin()); h.push_back(c.out); }
    drawGrid(g, c, G, [&](int i, int r)
    {
        const float lvl = juce::jlimit(0.0f, 1.0f, (h[(size_t) i] + 60) / 60), half = (G.rows - 1) / 2.0f;
        return std::abs(r - half) <= lvl * half + 0.01f && lvl > 0 ? (i == G.cols - 1 ? RED : WHITE) : OFF;
    });
}
static juce::Colour screen(const Dot& d, Ctx&) { return d.n == "seg" ? OFF : d.c; }
HW_ENTRY(Room, room3, with(Spec {
    { { "", "space", { -120, -40, 40, 120 } }, { "PRE", "pre" }, { "LOW CUT", "lowcut" }, { "HIGH CUT", "highcut" }, { "MIX", "mix" } },
    { { "LOAD IR", loadIR, {} } },
    { { "HALL  2.4 S", [](SWEffect& p) { const char* n[] { "SMALL ROOM", "HALL", "PLATE", "CUSTOM IR" }; return juce::String(n[juce::jlimit(0, 3, p.geti("space"))]); } } } }, screen, history))
