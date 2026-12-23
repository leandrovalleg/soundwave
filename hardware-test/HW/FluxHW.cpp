#include "Common.h"
#undef SW_ENTRY
#define SW_ENTRY(x)
#include "Flux.cpp"
#include "hwui.h"
#include "HWData.h"
using namespace hwui;
HW_ENTRY(Flux, flux3, Spec {
    { { "FREQ", "freq" }, { "Q", "q" }, { "THRESH", "thr" }, { "RATIO", "ratio" }, { "RANGE", "range" }, { "ATTACK", "att" }, { "RELEASE", "rel" } },
    { { "LISTEN", toggle("listen"), is("listen", 1) } },
    { { "2.4 KHZ . CUT -6.0 DB", [](SWEffect& p) { return hzTxt(p.get("freq")) + " . CUT -" + num(p.get("range"), 1) + " DB"; } } } })
