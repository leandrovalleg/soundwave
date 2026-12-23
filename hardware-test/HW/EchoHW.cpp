#include "Common.h"
#undef SW_ENTRY
#define SW_ENTRY(x)
#include "Echo.cpp"
#include "hwui.h"
#include "HWData.h"
using namespace hwui;
HW_ENTRY(Echo, echo3, Spec {
    { { "TIME", "time" }, { "FEEDBACK", "fb" }, { "LOW CUT", "lc" }, { "HIGH CUT", "hc" }, { "MIX", "mix" } },
    { { "1/2", choose("sync", 6), is("sync", 6) }, { "1/4", choose("sync", 1), is("sync", 1) }, { "1/8", choose("sync", 2), is("sync", 2) },
      { "1/8D", choose("sync", 3), is("sync", 3) }, { "1/8T", choose("sync", 4), is("sync", 4) }, { "1/16", choose("sync", 5), is("sync", 5) },
      { "P-P", toggle("pp"), is("pp", 1) }, { "~", choose("sync", 0), is("sync", 0) } },
    { { "350", [](SWEffect& p) { return num(dynamic_cast<Echo&>(p).delayMs()); } } } })
