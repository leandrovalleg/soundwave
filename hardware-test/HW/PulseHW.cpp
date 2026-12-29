#include "Common.h"
#undef SW_ENTRY
#define SW_ENTRY(x)
#include "Pulse.cpp"
#include "hwui.h"
#include "HWData.h"
using namespace hwui;
static HW<Pulse>& hw(SWEffect& p) { return dynamic_cast<HW<Pulse>&>(p); }
static Act pad(int i) { return [=](SWEffect& p) { hw(p).sel = i; hw(p).hits |= 1u << i; }; }   // tap = select + play
static On padIs(int i) { return [=](SWEffect& p) { return hw(p).sel == i; }; }
static Spec::Knob drum(const char* label, const char* suffix)
{ return { label, "", {}, [=](SWEffect& p) { return juce::String(pulse::pads[hw(p).sel]) + suffix; } }; }
// PLAY runs the 16-step pattern at 120 BPM: the lit step column sweeps the grille and the pads fire
static const char* pat[8] { "x...x...x...x...", "....x.......x...", "..x...x...x...x.", "x.x.x.x.x.x.x.x.",
                            "..............x.", "......x.....x...", "...x.......x....", ".x.....x..x....." };
static bool playing = false; static int lastStep = -1;
static juce::Colour screen(const Dot& d, Ctx& c)
{
    if (! playing || d.n != "led") return d.c;
    const int step = (int) (c.t * 8) % 16, c0 = d.ncol * step / 16, c1 = d.ncol * (step + 1) / 16;
    return d.col >= c0 && d.col < c1 ? (d.c.isTransparent() ? WHITE.withAlpha(0.35f) : RED) : d.c;
}
static void sequencer(juce::Graphics&, Ctx& c)
{
    const int step = (int) (c.t * 8) % 16;
    if (playing && step != lastStep)
        for (int i = 0; i < 8; ++i) if (pat[i][step] == 'x') hw(c.p).hits |= 1u << i;
    lastStep = step;
}
HW_ENTRY(Pulse, pulse3, with(Spec {
    { drum("TUNE", "_tune"), drum("DECAY", "_dec"), drum("TONE", "_tone"), drum("LEVEL", "_lvl"), { "@95,-2.5", "gain" } },   // VOL = edge thumbwheel
    { { "pad#0", pad(0), padIs(0) }, { "pad#1", pad(1), padIs(1) }, { "pad#2", pad(2), padIs(2) }, { "pad#3", pad(3), padIs(3) },
      { "pad#4", pad(4), padIs(4) }, { "pad#5", pad(5), padIs(5) }, { "pad#6", pad(6), padIs(6) }, { "pad#7", pad(7), padIs(7) },
      { "PLAY", [](SWEffect&) { playing = true; }, [](SWEffect&) { return playing; } }, { "STOP", [](SWEffect&) { playing = false; }, {} } },
    {} }, screen, sequencer))
