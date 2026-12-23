#include "Common.h"
#undef SW_ENTRY
#define SW_ENTRY(x)
#include "Swirl.cpp"
#include "hwui.h"
#include "HWData.h"
using namespace hwui;
HW_ENTRY(Swirl, swirl3, Spec {
    { { "RATE", "rate" }, { "DEPTH", "depth" }, { "DELAY", "delay" }, { "FEEDBK", "fb" }, { "MIX", "mix" } }, {}, {} })
