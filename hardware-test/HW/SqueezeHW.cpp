#include "Common.h"
#undef SW_ENTRY
#define SW_ENTRY(x)
#include "Squeeze.cpp"
#include "hwui.h"
#include "HWData.h"
using namespace hwui;
static Act ratio(float v) { return [=](SWEffect& p) { setReal(p, "ratio", v); }; }
static On ratioIs(float v) { return [=](SWEffect& p) { return std::abs(p.get("ratio") - v) < 0.05f; }; }
static Act meter(int i) { return [=](SWEffect& p) { dynamic_cast<HW<Squeeze>&>(p).sel = i; }; }   // meter source is UI-only
static On meterIs(int i) { return [=](SWEffect& p) { return dynamic_cast<HW<Squeeze>&>(p).sel == i; }; }
HW_ENTRY(Squeeze, squeeze3, Spec {
    { { "THRESHOLD", "thr" }, { "GAIN", "makeup" }, { "ATTACK", "att" }, { "RELEASE", "rel" }, { "MIX", "mix" } },
    { { "2:1", ratio(2), ratioIs(2) }, { "4:1", ratio(4), ratioIs(4) }, { "8:1", ratio(8), ratioIs(8) }, { "20:1", ratio(20), ratioIs(20) },
      { "GR", meter(0), meterIs(0) }, { "IN", meter(1), meterIs(1) }, { "OUT", meter(2), meterIs(2) } },
    {} })
