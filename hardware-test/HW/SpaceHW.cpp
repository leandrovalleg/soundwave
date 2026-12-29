#include "Common.h"
#undef SW_ENTRY
#define SW_ENTRY(x)
#include "Space.cpp"
#include "hwui.h"
#include "HWData.h"
using namespace hwui;
// ripples run out through the dome dot rings; SIZE slows them, the signal makes them brighter
static juce::Colour screen(const Dot& d, Ctx& c)
{
    const float r = std::hypot(d.x - 24, d.y - 22); const float ring = r / 34;
    const double ph = c.t * (0.9 - 0.6 * c.p.get("size") / 100);
    const float k = (float) (ph - std::floor(ph)), e = std::abs(ring - k);
    const float lvl = juce::jlimit(0.15f, 1.0f, (c.out + 48) / 48);
    const auto base = d.c.isTransparent() ? juce::Colour(150, 220, 230) : d.c;
    return base.withAlpha(juce::jlimit(0.12f, 1.0f, (1 - e * 5) * lvl));
}
HW_ENTRY(Space, space3, with(Spec {
    { { "SIZE", "size" }, { "DAMP", "damp" }, { "WIDTH", "width" }, { "PRE", "pre" }, { "LOW CUT", "lowcut" }, { "MIX", "mix" } }, {}, {} }, screen))
