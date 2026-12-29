#include "Common.h"
#undef SW_ENTRY
#define SW_ENTRY(x)
#include "Prism.cpp"
#include "hwui.h"
#include "HWData.h"
using namespace hwui;
// Knobs repeat per band column: FREQ x6 (LC LS B1 B2 HS HC), GAIN x4 (LS B1 B2 HS), Q x2 (B1 B2).
// the response curve is computed by the EQ itself and plotted as a row of dots
static juce::Colour screen(const Dot& d, Ctx&) { return d.n == "tap" ? OFF : d.c; }
static void curve(juce::Graphics& g, Ctx& c)
{
    constexpr int N = 80; double hz[N]; float dbv[N];
    for (int i = 0; i < N; ++i) hz[i] = 20 * std::pow(1000.0, i / (N - 1.0));
    dynamic_cast<HasResponse&>(c.p).responseDb(hz, dbv, N);
    float sp[N]; spectrum(c.p, sp, N, 20, 20000);                       // live output spectrum, dim, behind the curve
    for (int i = 0; i < N; ++i)
        for (float y = 26; y < 26 + juce::jlimit(0.0f, 1.0f, (sp[i] + 72) / 66) * 26; y += 1.4f)
            glowDot(g, juce::Rectangle<float>(0.7f * c.K, 0.7f * c.K).withCentre(c.px(-9 + i * 104.0f / (N - 1), y)), WHITE.withAlpha(0.22f), false);
    for (int i = 0; i < N; ++i)
    {
        const float y = 39 + juce::jlimit(-14.0f, 14.0f, dbv[i] / 18 * 12);
        glowDot(g, juce::Rectangle<float>(0.9f * c.K, 0.9f * c.K).withCentre(c.px(-9 + i * 104.0f / (N - 1), y)), std::abs(dbv[i]) > 0.5f ? RED : WHITE, false);
    }
}
HW_ENTRY(Prism, prism3, with(Spec {
    { { "FREQ#0", "lc_f" }, { "FREQ#1", "ls_f" }, { "FREQ#2", "b1_f" }, { "FREQ#3", "b2_f" }, { "FREQ#4", "hs_f" }, { "FREQ#5", "hc_f" },
      { "GAIN#0", "ls_g" }, { "GAIN#1", "b1_g" }, { "GAIN#2", "b2_g" }, { "GAIN#3", "hs_g" },
      { "Q#0", "b1_q" }, { "Q#1", "b2_q" }, { "OUTPUT", "out" } },
    { { "fkey#0", toggle("lc_on"), is("lc_on", 1) }, { "fkey#1", toggle("hc_on"), is("hc_on", 1) } },
    { { "B1  .  320 HZ  .  +4.5 DB  .  Q 1.2", [](SWEffect& p)
        { const float g = p.get("b1_g"); return "B1  .  " + hzTxt(p.get("b1_f")) + "  .  " + (g >= 0 ? "+" : "") + num(g, 1) + " DB  .  Q " + num(p.get("b1_q"), 1); } } } }, screen, curve))
