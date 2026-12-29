#include "Common.h"
#undef SW_ENTRY
#define SW_ENTRY(x)
#include "Sway.cpp"
#include "hwui.h"
#include "HWData.h"
using namespace hwui;
// one-row L-C-R bar: PAN moves a lit dot across, TREM pulses the centre; shape / rate / sync from the params
static juce::Colour screen(const Dot& d, Ctx& c)
{
    const float sync[] { 0, 0.5f, 1, 2, 4, 8 };   // Hz at 120 BPM
    const int s = c.p.geti("sync"); const double hz = s ? sync[s] : c.p.get("rate");
    const float v = lfo(c.p.geti("shape"), c.t * hz) * c.p.get("depth") / 100;
    if (c.p.geti("mode") == 0)
    {
        const float pos = (0.5f + 0.5f * v) * (d.ncol - 1), e = std::abs(d.col - pos);
        return e < 0.5f ? RED : e < 1.5f ? RED.withAlpha(0.35f) : OFF;
    }
    const int mid = d.ncol / 2; const float lvl = 0.5f + 0.5f * v;
    return std::abs(d.col - mid) <= (int) std::round(lvl * mid) ? RED.withAlpha(0.3f + 0.7f * lvl) : OFF;
}
HW_ENTRY(Sway, sway3, with(Spec {
    { { "DEPTH", "depth" }, { "RATE", "rate" }, { "SYNC", "sync", { -125, -75, -25, 25, 75, 125 } } },
    { { "SINE", choose("shape", 0), is("shape", 0) }, { "TRI", choose("shape", 1), is("shape", 1) }, { "SQUARE", choose("shape", 2), is("shape", 2) },
      { "PAN", choose("mode", 0), is("mode", 0) }, { "TREM", choose("mode", 1), is("mode", 1) } },
    { { "1/4", [](SWEffect& p) { const char* n[] { "FREE", "1/1", "1/2", "1/4", "1/8", "1/16" }; return juce::String(n[p.geti("sync")]); } } } }, screen))
