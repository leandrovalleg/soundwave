#include "Common.h"
#undef SW_ENTRY
#define SW_ENTRY(x)
#include "Wall.cpp"
#include "hwui.h"
#include "HWData.h"
using namespace hwui;
HW_ENTRY(Wall, wall3, Spec {
    { { "INPUT", "gain" }, { "CEILING", "ceil" }, { "RELEASE", "rel" } }, {},
    { { "-0.3", [](SWEffect& p) { return num(p.get("ceil"), 1); } } } })
