#include "Common.h"
#undef SW_ENTRY
#define SW_ENTRY(x)
#include "Flux.cpp"
#include "hwui.h"
#include "HWData.h"
using namespace hwui;
// live output spectrum (columns near FREQ turn red while cutting) + CUT bar (bottom) showing the dynamic cut
static float cutOf(Ctx& c) { return juce::jlimit(0.0f, 1.0f, (c.in - c.out) / juce::jmax(1.0f, c.p.get("range"))); }
static void spec(juce::Graphics& g, Ctx& c)
{
    const auto G = gridOf(c, "seg", -1e9f, 1e9f, -60); if (G.cols == 0) return;
    std::vector<float> s((size_t) G.cols); spectrum(c.p, s.data(), G.cols);
    const float f = c.p.get("freq"), q = juce::jmax(0.3f, c.p.get("q")), cut = cutOf(c);
    drawGrid(g, c, G, [&](int i, int r)
    {
        const float fc = 30 * std::pow(16000.0f / 30, (i + 0.5f) / G.cols), lvl = juce::jlimit(0.0f, 1.0f, (s[(size_t) i] + 72) / 66);
        if (r >= (int) std::round(lvl * G.rows)) return OFF;
        return std::abs(std::log2(fc / f)) < 0.6f / q && cut > 0.02f ? RED : WHITE;
    });
}
static juce::Colour screen(const Dot& d, Ctx& c)
{
    if (d.n == "seg" && d.y > -60) return OFF;     // drawn as a full matrix by spec()
    if (d.y > -60) return d.c;
    const float cut = cutOf(c);
    return d.u <= cut ? RED : OFF;
}
HW_ENTRY(Flux, flux3, with(Spec {
    { { "FREQ", "freq" }, { "Q", "q" }, { "THRESH", "thr" }, { "RATIO", "ratio" }, { "RANGE", "range" }, { "ATTACK", "att" }, { "RELEASE", "rel" } },
    { { "LISTEN", toggle("listen"), is("listen", 1) } },
    { { "2.4 KHZ . CUT -6.0 DB", [](SWEffect& p) { return hzTxt(p.get("freq")) + " . CUT -" + num(p.get("range"), 1) + " DB"; } } } }, screen, spec))
