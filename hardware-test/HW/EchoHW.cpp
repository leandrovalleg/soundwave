#include "Common.h"
#undef SW_ENTRY
#define SW_ENTRY(x)
#include "Echo.cpp"
#include "hwui.h"
#include "HWData.h"
using namespace hwui;
// repeats: a column per 75 ms, tap n at n * delay, height fb^n, flashing when input hits
static double lastHit = -10; static float prevIn = -90;
static juce::Colour screen(const Dot& d, Ctx& c)
{
    if (d.col == 0 && d.row == 0) { if (c.in > -24 && prevIn <= -24) lastHit = c.t; prevIn = c.in; }
    const float ms = dynamic_cast<Echo&>(c.p).delayMs(), fb = c.p.get("fb") / 100, colMs = 75;
    for (int n = 0; n < 40; ++n)
    {
        const float amp = std::pow(fb, (float) n); if (amp < 0.03f) break;
        if (d.col != (int) std::round(n * ms / colMs)) continue;
        if (std::abs(d.v - 0.5f) > 0.5f * amp + 0.01f) return OFF;
        const float dt = (float) (c.t - lastHit) - n * ms / 1000, flash = dt >= 0 && dt < 0.6f ? std::exp(-dt * 6) : 0;
        return RED.withAlpha(0.35f + 0.65f * juce::jmax(amp * 0.6f, flash));
    }
    return OFF;
}
HW_ENTRY(Echo, echo3, with(Spec {
    { { "TIME", "time" }, { "FEEDBACK", "fb" }, { "LOW CUT", "lc" }, { "HIGH CUT", "hc" }, { "MIX", "mix" } },
    { { "1/2", choose("sync", 6), is("sync", 6) }, { "1/4", choose("sync", 1), is("sync", 1) }, { "1/8", choose("sync", 2), is("sync", 2) },
      { "1/8D", choose("sync", 3), is("sync", 3) }, { "1/8T", choose("sync", 4), is("sync", 4) }, { "1/16", choose("sync", 5), is("sync", 5) },
      { "P-P", toggle("pp"), is("pp", 1) }, { "~", choose("sync", 0), is("sync", 0) } },
    { { "350", [](SWEffect& p) { return num(dynamic_cast<Echo&>(p).delayMs()); } } } }, screen))
