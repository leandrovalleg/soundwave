#include "Common.h"
#undef SW_ENTRY
#define SW_ENTRY(x)
#include "Jet.cpp"
#include "hwui.h"
#include "HWData.h"
using namespace hwui;
static float lastWidth = 90;   // MONO remembers the stereo phase it replaced
HW_ENTRY(Jet, jet3, Spec {
    { { "RATE", "rate" }, { "DEPTH", "depth" }, { "DELAY", "delay" }, { "FEEDBK", "fb" }, { "WIDTH", "width" }, { "MIX", "mix" } },
    { { "INV", [](SWEffect& p) { setReal(p, "fb", -p.get("fb")); }, [](SWEffect& p) { return p.get("fb") < 0; } },
      { "MONO", [](SWEffect& p) { if (p.get("width") > 0) { lastWidth = p.get("width"); setReal(p, "width", 0); } else setReal(p, "width", lastWidth); },
                [](SWEffect& p) { return p.get("width") == 0; } } },
    { { "2.0 MS", [](SWEffect& p) { return num(p.get("delay"), 1) + " MS"; } } } })
