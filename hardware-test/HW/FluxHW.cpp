#include "Common.h"
#undef SW_ENTRY
#define SW_ENTRY(x)
#include "Flux.cpp"
#include "hwui.h"
#include "HWData.h"
using namespace hwui;
// CUT bar (bottom) shows the dynamic cut; the spectrum screen keeps its render
static juce::Colour screen(const Dot& d, Ctx& c)
{
    if (d.y > -60) return d.c;
    const float cut = juce::jlimit(0.0f, 1.0f, (c.in - c.out) / juce::jmax(1.0f, c.p.get("range")));
    return d.u <= cut ? RED : OFF;
}
HW_ENTRY(Flux, flux3, with(Spec {
    { { "FREQ", "freq" }, { "Q", "q" }, { "THRESH", "thr" }, { "RATIO", "ratio" }, { "RANGE", "range" }, { "ATTACK", "att" }, { "RELEASE", "rel" } },
    { { "LISTEN", toggle("listen"), is("listen", 1) } },
    { { "2.4 KHZ . CUT -6.0 DB", [](SWEffect& p) { return hzTxt(p.get("freq")) + " . CUT -" + num(p.get("range"), 1) + " DB"; } } } }, screen))
