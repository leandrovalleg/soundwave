#include "Common.h"
#undef SW_ENTRY
#define SW_ENTRY(x)
#include "Wall.cpp"
#include "hwui.h"
#include "HWData.h"
using namespace hwui;
// graphite block: IN | GR | OUT columns rise with the signal; top rows red
static juce::Colour screen(const Dot& d, Ctx& c)
{
    const float gr = juce::jmax(0.0f, c.in + c.p.get("gain") - c.out);
    const float lvl = d.x < -11 ? (c.in + 48) / 48 : d.x > 11 ? (c.out + 48) / 48 : gr / 12;
    const bool on = d.x > -11 && d.x < 11 ? 1 - d.v <= lvl : d.v <= lvl;
    return on ? (d.v > 0.8f ? RED : WHITE) : OFF;
}
HW_ENTRY(Wall, wall3, with(Spec {
    { { "INPUT", "gain" }, { "CEILING", "ceil" }, { "RELEASE", "rel" } }, {},
    { { "-0.3", [](SWEffect& p) { return num(p.get("ceil"), 1); } } } }, screen))
