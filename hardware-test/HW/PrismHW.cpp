#include "Common.h"
#undef SW_ENTRY
#define SW_ENTRY(x)
#include "Prism.cpp"
#include "hwui.h"
#include "HWData.h"
using namespace hwui;
// Knobs repeat per band column: FREQ x6 (LC LS B1 B2 HS HC), GAIN x4 (LS B1 B2 HS), Q x2 (B1 B2).
HW_ENTRY(Prism, prism3, Spec {
    { { "FREQ#0", "lc_f" }, { "FREQ#1", "ls_f" }, { "FREQ#2", "b1_f" }, { "FREQ#3", "b2_f" }, { "FREQ#4", "hs_f" }, { "FREQ#5", "hc_f" },
      { "GAIN#0", "ls_g" }, { "GAIN#1", "b1_g" }, { "GAIN#2", "b2_g" }, { "GAIN#3", "hs_g" },
      { "Q#0", "b1_q" }, { "Q#1", "b2_q" }, { "OUTPUT", "out" } },
    { { "fkey#0", toggle("lc_on"), is("lc_on", 1) }, { "fkey#1", toggle("hc_on"), is("hc_on", 1) } },
    { { "B1  .  320 HZ  .  +4.5 DB  .  Q 1.2", [](SWEffect& p)
        { const float g = p.get("b1_g"); return "B1  .  " + hzTxt(p.get("b1_f")) + "  .  " + (g >= 0 ? "+" : "") + num(g, 1) + " DB  .  Q " + num(p.get("b1_q"), 1); } } } })
