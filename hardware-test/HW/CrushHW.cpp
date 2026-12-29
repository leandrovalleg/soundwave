#include "Common.h"
#undef SW_ENTRY
#define SW_ENTRY(x)
#include "Crush.cpp"
#include "hwui.h"
#include "HWData.h"
using namespace hwui;
// pixel pads: a stepped level per column, refreshed at a rate set by SAMPLE RATE, coarser with fewer BITS
static juce::Colour screen(const Dot& d, Ctx& c)
{
    const float lvl = juce::jlimit(0.0f, 1.0f, (c.out + 48) / 48), steps = juce::jmax(2.0f, c.p.get("bits") / 2);
    const int tick = (int) (c.t * (2 + c.p.get("rate") / 3000));
    const float jit = juce::Random((juce::int64) (tick * 31 + d.col)).nextFloat() * (0.4f + c.p.get("jitter") / 100);
    const float h = std::floor((lvl * 0.8f + jit * 0.5f) * steps) / steps;
    if (d.v > h) return OFF;
    return d.n == "pxbase" ? RED : WHITE;
}
HW_ENTRY(Crush, crush3, with(Spec {
    { { "BITS", "bits" }, { "RATE", "rate" }, { "JITTER", "jitter" }, { "MIX", "mix" }, { "OUTPUT", "out" } },
    { { "FILTER", toggle("filt"), is("filt", 1) } }, {} }, screen))
