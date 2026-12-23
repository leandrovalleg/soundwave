#include "Common.h"
#undef SW_ENTRY
#define SW_ENTRY(x)
#include "Glow.cpp"
#include "hwui.h"
#include "HWData.h"
using namespace hwui;
HW_ENTRY(Glow, glow3, Spec {
    { { "DRIVE", "drive" }, { "WARMTH", "bias" }, { "TONE", "tone" }, { "MIX", "mix" }, { "OUTPUT", "out" } }, {}, {} })
