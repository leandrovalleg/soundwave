#include "Common.h"
#undef SW_ENTRY
#define SW_ENTRY(x)
#include "Swirl.cpp"
#include "hwui.h"
#include "HWData.h"
using namespace hwui;
// two chorus voices sweep the dot screen: white = voice 1, red = voice 2 (DELAY offsets its phase)
static juce::Colour screen(const Dot& d, Ctx& c)
{
    const double ph = c.t * c.p.get("rate"); const float dep = 0.15f + 0.85f * c.p.get("depth") / 100;
    auto row = [&](double off) { return (int) std::round((0.5f + 0.45f * dep * lfo(0, ph + d.u * 2 + off)) * (d.nrow - 1)); };
    if (d.row == row(0)) return WHITE;
    if (d.row == row(0.25 + c.p.get("delay") / 60)) return RED;
    return OFF;
}
HW_ENTRY(Swirl, swirl3, with(Spec {
    { { "RATE", "rate" }, { "DEPTH", "depth" }, { "DELAY", "delay" }, { "FEEDBK", "fb" }, { "MIX", "mix" } }, {}, {} }, screen))
