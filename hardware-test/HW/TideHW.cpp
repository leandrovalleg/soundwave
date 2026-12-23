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
HW_ENTRY(Tide, tide3, make())
