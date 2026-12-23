#include "Common.h"
#undef SW_ENTRY
#define SW_ENTRY(x)
#include "Sway.cpp"
#include "hwui.h"
#include "HWData.h"
using namespace hwui;
HW_ENTRY(Sway, sway3, Spec {
    { { "DEPTH", "depth" }, { "RATE", "rate" }, { "SYNC", "sync", { -125, -75, -25, 25, 75, 125 } } },
    { { "SINE", choose("shape", 0), is("shape", 0) }, { "TRI", choose("shape", 1), is("shape", 1) }, { "SQUARE", choose("shape", 2), is("shape", 2) },
      { "PAN", choose("mode", 0), is("mode", 0) }, { "TREM", choose("mode", 1), is("mode", 1) } },
    { { "1/4", [](SWEffect& p) { const char* n[] { "FREE", "1/1", "1/2", "1/4", "1/8", "1/16" }; return juce::String(n[p.geti("sync")]); } } } })
