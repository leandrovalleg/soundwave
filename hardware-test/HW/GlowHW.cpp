#include "Common.h"
#undef SW_ENTRY
#define SW_ENTRY(x)
#include "Glow.cpp"
#include "hwui.h"
#include "HWData.h"
using namespace hwui;
// heat rings under the frosted window: DRIVE lights more rings, the signal makes them breathe
static juce::Colour screen(const Dot& d, Ctx& c)
{
    const float r = std::hypot(d.x + 24, d.y - 22); const int ring = (int) std::round((r - 5) / 5.6f);
    const float rings = 1 + c.p.get("drive") / 36 * 4, lvl = juce::jlimit(0.0f, 1.0f, (c.out + 40) / 40);
    if (ring > rings) return OFF;
    const auto base = d.c.isTransparent() ? RED : d.c;
    return base.withAlpha(juce::jlimit(0.25f, 1.0f, 0.45f + 0.55f * lvl - 0.08f * ring + 0.05f * (float) std::sin(c.t * 9 + ring)));
}
HW_ENTRY(Glow, glow3, with(Spec {
    { { "DRIVE", "drive" }, { "WARMTH", "bias" }, { "TONE", "tone" }, { "MIX", "mix" }, { "OUTPUT", "out" } }, {}, {} }, screen))
