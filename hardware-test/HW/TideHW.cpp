#include "Common.h"
#undef SW_ENTRY
#define SW_ENTRY(x)
#include "Tide.cpp"
#include "hwui.h"
#include "HWData.h"
using namespace hwui;
static Spec make()
{
    Spec s {
        { { "POSITION#0", "o1_pos" }, { "LEVEL#0", "o1_lvl" }, { "SEMI#0", "o1_semi" }, { "POSITION#1", "o2_pos" }, { "LEVEL#1", "o2_lvl" }, { "SEMI#1", "o2_semi" },
          { "UNISON", "uni" }, { "DETUNE", "detune" }, { "SPREAD", "spread" }, { "NOISE", "noise" },
          { "CUTOFF", "cut" }, { "RES", "res" }, { "ENV", "fenv" }, { "KEY TRK", "ktrk" },
          { "A#0", "a" }, { "D#0", "d" }, { "S#0", "s" }, { "R#0", "r" }, { "A#1", "fa" }, { "D#1", "fd" }, { "S#1", "fs" }, { "R#1", "fr" },
          { "RATE", "lrate" }, { "> POS", "lpos" }, { "> CUT", "lcut" }, { "AMOUNT", "lamt" }, { "VOLUME", "gain" } },
        { { "LP", choose("ftype", 0), is("ftype", 0) }, { "BP", choose("ftype", 1), is("ftype", 1) }, { "HP", choose("ftype", 2), is("ftype", 2) },
          { "<", [](SWEffect& p) { setReal(p, "ldest", (float) juce::jmax(0, p.geti("ldest") - 1)); }, {} },
          { ">", [](SWEffect& p) { setReal(p, "ldest", (float) juce::jmin(tide::lfoDests.size() - 1, p.geti("ldest") + 1)); }, {} } },
        { { "UNI 4", [](SWEffect& p) { return "UNI " + num(p.get("uni")); } },
          { "PITCH", [](SWEffect& p) { return tide::lfoDests[p.geti("ldest")].toUpperCase(); } } } };
    const char* bank[] { "B", "H", "V", "C", "D" };
    for (int o = 0; o < 2; ++o)
        for (int i = 0; i < 5; ++i)
        {
            const juce::String id = "o" + juce::String(o + 1) + "_bank";
            s.keys.push_back({ juce::String(bank[i]) + "#" + juce::String(o), choose(id, i), is(id, i) });
        }
    const char* shp[] { "SIN", "TRI", "SAW", "SQR", "RND" };
    for (int i = 0; i < 5; ++i) s.keys.push_back({ shp[i], choose("lshape", i), is("lshape", i) });
    return s;
}
// screens: each OSC plots its wavetable frame (bank + position), FILTER its response, the two ENVs their ADSR, OUT the level
static float adsr(float u, float a, float d, float s, float r)
{
    const float hold = (a + d + r) * 0.35f, T = a + d + hold + r, t = u * T;
    return t < a ? t / a : t < a + d ? 1 - (1 - s) * (t - a) / d : t < a + d + hold ? s : s * (1 - (t - a - d - hold) / r);
}
static void screens(juce::Graphics& g, Ctx& c)
{
    auto& p = c.p; const auto& bk = tide::banks().b;
    for (int o = 0; o < 2; ++o)
    {
        const auto n = "o" + juce::String(o + 1);
        const auto& bank = bk[(size_t) juce::jlimit(0, (int) bk.size() - 1, p.geti((n + "_bank").toRawUTF8()))];
        const float pos = p.get((n + "_pos").toRawUTF8()), lvl = p.get((n + "_lvl").toRawUTF8());
        drawTrace(g, c, gridOf(c, "tap", o ? -126.0f : -175.0f, o ? -91.0f : -140.0f),
                  [&](float u) { return 0.5f + 0.45f * tide::read(bank, pos, u * 0.999); }, lvl > 0.01f ? RED : WHITE.withAlpha(0.35f));
    }
    const int ft = p.geti("ftype"); const float fc = p.get("cut"), Q = 0.7f + p.get("res") * 6;
    drawTrace(g, c, gridOf(c, "tap", -34, 2), [&](float u)
    {
        const float x = 20 * std::pow(1000.0f, u) / fc, den = std::sqrt((1 - x * x) * (1 - x * x) + (x / Q) * (x / Q));
        const float m = (ft == 0 ? 1 : ft == 1 ? x / Q : x * x) / den;
        return (db(m) + 30) / 42;
    }, RED);
    drawTrace(g, c, gridOf(c, "tap", 15, 43), [&](float u) { return adsr(u, p.get("a"), p.get("d"), p.get("s"), p.get("r")); }, RED);
    drawTrace(g, c, gridOf(c, "tap", 51, 80), [&](float u) { return adsr(u, p.get("fa"), p.get("fd"), p.get("fs"), p.get("fr")); }, RED);
}
static juce::Colour meter(const Dot& d, Ctx& c)
{
    if (d.x < 150) return OFF;                                    // drawn by screens()
    const float lvl = juce::jlimit(0.0f, 1.0f, (c.out + 48) / 48);
    return d.v <= lvl && lvl > 0 ? (d.v > 0.85f ? RED : WHITE) : OFF;
}
HW_ENTRY(Tide, tide3, with(make(), meter, screens))
