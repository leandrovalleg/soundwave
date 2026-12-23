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
// the frosted meter shows the selected KEY as a big dot letter
static juce::Colour screen(const Dot& d, Ctx&) { return d.n == "mdot" ? OFF : d.c; }
static void letter(juce::Graphics& g, Ctx& c)
{
    g.setFont(sw::display(15 * c.K));
    const auto r = juce::Rectangle<float>(30 * c.K, 18 * c.K).withCentre(c.px(0, 0.6f));
    for (auto al : { 0.25f, 1.0f })
    { g.setColour(RED.withAlpha(al)); g.drawText(Tune::keys[c.p.geti("key")], r, juce::Justification::centred); }
}
HW_ENTRY(Tune, tune3, with(make(), screen, letter))
