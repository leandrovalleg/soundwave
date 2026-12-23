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
HW_ENTRY(Pulse, pulse3, Spec {
    { drum("TUNE", "_tune"), drum("DECAY", "_dec"), drum("TONE", "_tone"), drum("LEVEL", "_lvl"), { "@95,-2.5", "gain" } },   // VOL = edge thumbwheel
    { { "pad#0", pad(0), padIs(0) }, { "pad#1", pad(1), padIs(1) }, { "pad#2", pad(2), padIs(2) }, { "pad#3", pad(3), padIs(3) },
      { "pad#4", pad(4), padIs(4) }, { "pad#5", pad(5), padIs(5) }, { "pad#6", pad(6), padIs(6) }, { "pad#7", pad(7), padIs(7) } },
    {} })
