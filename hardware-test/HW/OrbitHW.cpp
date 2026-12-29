#include "Common.h"
#undef SW_ENTRY
#define SW_ENTRY(x)
#include "Orbit.cpp"
#include "hwui.h"
#include "HWData.h"
using namespace hwui;
// two dot rings; the phase notches (red) orbit at RATE, inner ring counter-rotating; CENTRE sets how many notches
static juce::Colour screen(const Dot& d, Ctx& c)
{
    const float gx = -28, gy = 17, dx = d.x - gx, dy = d.y - gy, r = std::hypot(dx, dy), a = std::atan2(dy, dx);
    if (r < 1.5f) return WHITE;
    const double ph = c.t * c.p.get("rate") * juce::MathConstants<double>::twoPi;
    const int n = 2 + (int) std::round(3 * std::log(c.p.get("centre") / 100) / std::log(80.0f));
    auto near = [&](float rr, int k, double rot) { for (int i = 0; i < k; ++i) { double e = std::remainder(a - (rot + i * juce::MathConstants<double>::twoPi / k), juce::MathConstants<double>::twoPi); if (std::abs(e) < 0.22) return true; } return false; };
    for (auto [R, k, dir] : { std::tuple { 11.0f, 2, -1.0 }, { 20.0f, n, 1.0 } })
        if (std::abs(r - R) < 0.95f) return near(R, k, dir * ph) ? RED : WHITE.withAlpha(0.85f);
    return OFF;
}
HW_ENTRY(Orbit, orbit3, with(Spec {
    { { "DEPTH", "depth" }, { "CENTRE", "centre" }, { "FEEDBK", "fb" }, { "MIX", "mix" }, { "@67,-31", "rate" } },   // RATE = edge thumbwheel
    { { "INV", [](SWEffect& p) { setReal(p, "fb", -p.get("fb")); }, [](SWEffect& p) { return p.get("fb") < 0; } } },
    { { "1.0 KHZ", [](SWEffect& p) { return hzTxt(p.get("centre")); } },
      { "0.4 HZ", [](SWEffect& p) { return num(p.get("rate"), 1) + " HZ"; } } } }, screen))
