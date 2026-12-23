#include "Common.h"
#undef SW_ENTRY
#define SW_ENTRY(x)
#include "Gate.cpp"
#include "hwui.h"
#include "HWData.h"
using namespace hwui;
// input meter bars: green below THRESHOLD, white above; the red threshold marker follows the knob
static juce::Colour screen(const Dot& d, Ctx& c)
{
    const float thr = (c.p.get("thr") + 80) / 80, lvl = (c.in + 80) / 80;
    if (d.n == "thr") return RED;
    if (d.n != "seg") return d.c;
    return d.v <= lvl ? (d.v > thr ? WHITE : juce::Colour(70, 230, 110)) : OFF;
}
HW_ENTRY(Gate, gate3, with(Spec {
    { { "THRESHOLD", "thr" }, { "RATIO", "ratio" }, { "ATTACK", "att" }, { "RELEASE", "rel" } }, {},
    { { "-40", [](SWEffect& p) { return num(p.get("thr")); } } } }, screen))
