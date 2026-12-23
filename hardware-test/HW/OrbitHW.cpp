#include "Common.h"
#undef SW_ENTRY
#define SW_ENTRY(x)
#include "Orbit.cpp"
#include "hwui.h"
#include "HWData.h"
using namespace hwui;
HW_ENTRY(Orbit, orbit3, Spec {
    { { "DEPTH", "depth" }, { "CENTRE", "centre" }, { "FEEDBK", "fb" }, { "MIX", "mix" }, { "@67,-31", "rate" } },   // RATE = edge thumbwheel
    { { "INV", [](SWEffect& p) { setReal(p, "fb", -p.get("fb")); }, [](SWEffect& p) { return p.get("fb") < 0; } } },
    { { "1.0 KHZ", [](SWEffect& p) { const float c = p.get("centre"); return c >= 1000 ? num(c / 1000, 1) + " KHZ" : num(c) + " HZ"; } } } })
