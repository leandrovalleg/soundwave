#include "Common.h"
#undef SW_ENTRY
#define SW_ENTRY(x)
#include "Tune.cpp"
#include "hwui.h"
#include "HWData.h"
using namespace hwui;
static const int nat[] { 0, 2, 4, 5, 7, 9, 11 }, sharp[] { 1, 3, 6, 8, 10 };
static Spec::Key pianoKey(juce::String label, int pc) { return { label, choose("key", pc), is("key", pc), true }; }   // selected = pressed darker
static Spec make()
{
    Spec s {
        { { "SPEED", "speed" }, { "AMOUNT", "amount" }, { "MIX", "mix" }, { "SCALE", "scale", { -140, -100, -60, -20, 20, 60, 100, 140 } } },
        { { "LOW", choose("range", 0), is("range", 0) }, { "MID", choose("range", 1), is("range", 1) }, { "HIGH", choose("range", 2), is("range", 2) } },
        { { "C MAJOR", [](SWEffect& p) { return (Tune::keys[p.geti("key")] + " " + Tune::scales[p.geti("scale")]).toUpperCase(); } } } };
    for (int k = 0; k < 22; ++k) s.keys.push_back(pianoKey("nkey#" + juce::String(k), nat[k % 7]));
    for (int k = 0; k < 15; ++k) s.keys.push_back(pianoKey("skey#" + juce::String(k), sharp[k % 5]));
    return s;
}
// the frosted meter: big letter = note heard, ring = cents off the scale note (±50 over ±135°)
static float heardMidi(Ctx& c) { const float f = dynamic_cast<Tune&>(c.p).heard; return f > 0 ? 69 + 12 * std::log2(f / 440) : -1; }
static juce::Colour screen(const Dot& d, Ctx& c)
{
    if (d.n == "mdot") return OFF;
    if (d.n != "cdot") return d.c;
    const float m = heardMidi(c), a = juce::radiansToDegrees(std::atan2(d.x, d.y));
    if (std::abs(a) < 3) return WHITE.withAlpha(m < 0 ? 0.35f : 1.0f);                      // in-tune mark
    if (m < 0) return WHITE.withAlpha(0.18f);
    const float target = 69 + 12 * std::log2(dynamic_cast<Tune&>(c.p).snap(440 * std::pow(2.0f, (m - 69) / 12)) / 440);
    const float deg = juce::jlimit(-135.0f, 135.0f, (m - target) * 100 * 2.7f);
    return (a * deg > 0 && std::abs(a) <= std::abs(deg) + 3) ? RED : WHITE.withAlpha(0.18f);
}
static void letter(juce::Graphics& g, Ctx& c)
{
    const float m = heardMidi(c);
    g.setFont(sw::display(15 * c.K));
    const auto r = juce::Rectangle<float>(30 * c.K, 18 * c.K).withCentre(c.px(0, 0.6f));
    const auto txt = m < 0 ? Tune::keys[c.p.geti("key")] : Tune::keys[((int) std::round(m) % 12 + 12) % 12];
    for (auto al : { 0.25f, m < 0 ? 0.35f : 1.0f })
    { g.setColour(RED.withAlpha(al)); g.drawText(txt, r, juce::Justification::centred); }
}
HW_ENTRY(Tune, tune3, with(make(), screen, letter))
