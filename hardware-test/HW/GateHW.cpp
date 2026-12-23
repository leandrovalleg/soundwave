#include "Common.h"
#undef SW_ENTRY
#define SW_ENTRY(x)
#include "Gate.cpp"
#include "hwui.h"
#include "HWData.h"
using namespace hwui;
HW_ENTRY(Gate, gate3, Spec {
    { { "THRESHOLD", "thr" }, { "RATIO", "ratio" }, { "ATTACK", "att" }, { "RELEASE", "rel" } }, {},
    { { "-40", [](SWEffect& p) { return num(p.get("thr")); } } } })
