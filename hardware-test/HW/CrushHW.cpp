#include "Common.h"
#undef SW_ENTRY
#define SW_ENTRY(x)
#include "Crush.cpp"
#include "hwui.h"
#include "HWData.h"
using namespace hwui;
HW_ENTRY(Crush, crush3, Spec {
    { { "BITS", "bits" }, { "RATE", "rate" }, { "JITTER", "jitter" }, { "MIX", "mix" }, { "OUTPUT", "out" } },
    { { "FILTER", toggle("filt"), is("filt", 1) } }, {} })
