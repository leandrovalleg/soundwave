#include "Common.h"
#undef SW_ENTRY
#define SW_ENTRY(x)
#include "Space.cpp"
#include "hwui.h"
#include "HWData.h"
using namespace hwui;
HW_ENTRY(Space, space3, Spec {
    { { "SIZE", "size" }, { "DAMP", "damp" }, { "WIDTH", "width" }, { "PRE", "pre" }, { "LOW CUT", "lowcut" }, { "MIX", "mix" } }, {}, {} })
