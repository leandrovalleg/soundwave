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
// the needle (a row of lit squares) swings with the gain reduction
static juce::Colour screen(const Dot& d, Ctx&) { return d.n == "needle" ? OFF : d.c; }
static void needle(juce::Graphics& g, Ctx& c)
{
    const float gr = juce::jlimit(0.0f, 20.0f, c.in - (c.out - c.p.get("makeup")));
    const float a = juce::degreesToRadians(-48 + 96 * (1 - std::pow(gr / 20, 0.55f)));
    for (int k = 0; k < 15; ++k)
    {
        const float rd = 8 + k * 1.5f;
        glowDot(g, juce::Rectangle<float>(0.75f * c.K, 0.75f * c.K).withCentre(c.px(std::sin(a) * rd, 7 + std::cos(a) * rd)), RED, false);
    }
}
HW_ENTRY(Squeeze, squeeze3, with(Spec {
    { { "THRESHOLD", "thr" }, { "GAIN", "makeup" }, { "ATTACK", "att" }, { "RELEASE", "rel" }, { "MIX", "mix" } },
    { { "2:1", ratio(2), ratioIs(2) }, { "4:1", ratio(4), ratioIs(4) }, { "8:1", ratio(8), ratioIs(8) }, { "20:1", ratio(20), ratioIs(20) },
      { "GR", meter(0), meterIs(0) }, { "IN", meter(1), meterIs(1) }, { "OUT", meter(2), meterIs(2) } },
    {} }, screen, needle))
