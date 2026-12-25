#include "Common.h"
#undef SW_ENTRY
#define SW_ENTRY(x)
#include "Jet.cpp"
#include "hwui.h"
#include "HWData.h"
using namespace hwui;
static float lastWidth = 90;   // MONO remembers the stereo phase it replaced
// L (white) and R (red) comb sweeps; WIDTH = their phase difference, RATE their speed
static juce::Colour screen(const Dot& d, Ctx& c)
{
    const double ph = c.t * c.p.get("rate"); const float dep = 0.2f + 0.8f * c.p.get("depth") / 100;
    auto row = [&](double off) { return (int) std::round((0.5f + 0.45f * dep * lfo(1, ph + d.u * 1.5 + off)) * (d.nrow - 1)); };
    const int l = row(0), r = row(c.p.get("width") / 360.0);
    if (d.row == l) return WHITE;
    if (d.row == r) return RED.withAlpha(0.9f);
    return OFF;
}
HW_ENTRY(Jet, jet3, with(Spec {
    { { "RATE", "rate" }, { "DEPTH", "depth" }, { "DELAY", "delay" }, { "FEEDBK", "fb" }, { "WIDTH", "width" }, { "MIX", "mix" } },
    { { "INV", [](SWEffect& p) { setReal(p, "fb", -p.get("fb")); }, [](SWEffect& p) { return p.get("fb") < 0; } },
      { "MONO", [](SWEffect& p) { if (p.get("width") > 0) { lastWidth = p.get("width"); setReal(p, "width", 0); } else setReal(p, "width", lastWidth); },
                [](SWEffect& p) { return p.get("width") == 0; } } },
    { { "2.0 MS", [](SWEffect& p) { return num(p.get("delay"), 1) + " MS"; } } } }, screen))
