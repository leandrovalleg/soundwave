// Generic hardware-render editor for the SoundWave HW test builds.
// Each plugin gets: <name>3_alu_hw.png (top-down render, 8 px/mm, indicators + readout text hidden) and
// <name>3_hw.json (knob / key / readout geometry in mm, exported by pulse3.py SHOT "hw").
// A small Spec per plugin maps the printed labels to real parameters; everything else is generic.
#pragma once
#include "Common.h"

namespace hwui
{
using Act = std::function<void(SWEffect&)>;
using On  = std::function<bool(SWEffect&)>;

struct Spec
{
    struct Knob    { juce::String label, param; std::vector<float> detents; };   // detents: angles (deg) of a choice selector
    struct Key     { juce::String label; Act press; On on; };                     // label "" + round key = BYPASS
    struct Readout { juce::String orig; std::function<juce::String(SWEffect&)> text; };
    std::vector<Knob> knobs; std::vector<Key> keys; std::vector<Readout> readouts;
};

inline juce::RangedAudioParameter* par(SWEffect& p, const juce::String& id) { return p.state.getParameter(id); }
inline void setReal(SWEffect& p, const juce::String& id, float v)
{
    if (auto* q = par(p, id)) { q->beginChangeGesture(); q->setValueNotifyingHost(q->convertTo0to1(v)); q->endChangeGesture(); }
}
inline Act choose(juce::String id, int idx) { return [=](SWEffect& p) { setReal(p, id, (float) idx); }; }
inline On  is(juce::String id, int idx)     { return [=](SWEffect& p) { return p.geti(id.toRawUTF8()) == idx; }; }
inline Act toggle(juce::String id)          { return [=](SWEffect& p) { setReal(p, id, p.geti(id.toRawUTF8()) ? 0.0f : 1.0f); }; }
inline juce::String num(float v, int dec = 0) { return dec ? juce::String(v, dec) : juce::String((int) std::round(v)); }
inline juce::String hz(float v) { return v >= 1000 ? juce::String(v / 1000, v >= 10000 ? 0 : 1) + "K" : juce::String((int) std::round(v)); }

// Wrapper: the engine untouched, plus a saved BYPASS for the round frosted button.
template <class P>
struct HW : P
{
    std::atomic<bool> bypassed { false };
    Spec spec;
    const char *png = nullptr, *json = nullptr; int pngSize = 0, jsonSize = 0;

    void processBlock(juce::AudioBuffer<float>& b, juce::MidiBuffer& m) override
    {
        if (bypassed) { if (P::getTotalNumInputChannels() == 0) b.clear(); m.clear(); return; }
        P::processBlock(b, m);
    }
    void setBypass(bool on) { bypassed = on; P::state.state.setProperty("hwbyp", on, nullptr); }
    void setStateInformation(const void* d, int n) override { P::setStateInformation(d, n); bypassed = (bool) P::state.state.getProperty("hwbyp", false); }
    juce::AudioProcessorEditor* createEditor() override;
};

template <class P>
struct Editor : juce::AudioProcessorEditor, juce::Timer
{
    HW<P>& p;
    juce::Image img;
    float K = 4, cx = 0, cy = 0;
    struct KnobUI { juce::Point<float> c; bool dark; const Spec::Knob* s; };
    struct KeyUI  { juce::Rectangle<float> r; bool round; const Spec::Key* s; bool bypass; };
    struct TextUI { juce::Point<float> c; float size; juce::String orig; const Spec::Readout* s; };
    std::vector<KnobUI> knobs; std::vector<KeyUI> keys; std::vector<TextUI> texts;
    int drag = -1, pressed = -1; float dragV = 0, dragY = 0; double focusUntil = 0; int focusKnob = -1;

    explicit Editor(HW<P>& proc) : juce::AudioProcessorEditor(proc), p(proc)
    {
        img = juce::ImageCache::getFromMemory(p.png, p.pngSize);
        auto J = juce::JSON::parse(juce::String::fromUTF8(p.json, p.jsonSize));
        K = (float) J["pxmm"]; cx = (float) J["cx"]; cy = (float) J["cy"];
        setSize((int) std::round((float) J["w"] * K), (int) std::round((float) J["h"] * K));
        auto find = [](auto& v, const juce::String& l) -> decltype(&v[0]) { for (auto& e : v) if (e.label == l) return &e; return nullptr; };
        for (auto& k : *J["knobs"].getArray())
            knobs.push_back({ pos(k["x"], k["y"]), (bool) k["dark"], find(p.spec.knobs, k["label"].toString()) });
        for (auto& k : *J["keys"].getArray())
        {
            const bool round = k["round"], byp = round && k["label"].toString().isEmpty();
            keys.push_back({ rect(k["x"], k["y"], k["w"], k["h"]), round, find(p.spec.keys, k["label"].toString()), byp });
        }
        for (auto& t : *J["texts"].getArray())
        {
            const juce::String o = t["text"].toString();
            const Spec::Readout* s = nullptr; for (auto& r : p.spec.readouts) if (r.orig == o) s = &r;
            texts.push_back({ pos(t["x"], t["y"]), (float) t["size"], o, s });
        }
        startTimerHz(30);
    }
    juce::Point<float> pos(const juce::var& x, const juce::var& y) const
    { return { ((float) x - cx) * K + getWidth() * 0.5f, (cy - (float) y) * K + getHeight() * 0.5f }; }
    juce::Rectangle<float> rect(const juce::var& x, const juce::var& y, const juce::var& w, const juce::var& h) const
    { return juce::Rectangle<float>((float) w * K, (float) h * K).withCentre(pos(x, y)); }
    void timerCallback() override { repaint(); }

    float angleOf(const KnobUI& k)
    {
        auto* q = k.s ? par(p, k.s->param) : nullptr;
        if (q == nullptr) return 0;
        if (! k.s->detents.empty())
        {
            const int n = (int) k.s->detents.size(), i = juce::jlimit(0, n - 1, (int) std::round(q->convertFrom0to1(q->getValue())));
            return k.s->detents[(size_t) i];
        }
        return -135 + 270 * q->getValue();
    }

    void paint(juce::Graphics& g) override
    {
        const auto red = juce::Colour(255, 40, 24);
        g.setImageResamplingQuality(juce::Graphics::highResamplingQuality);
        g.drawImage(img, getLocalBounds().toFloat());
        for (int i = 0; i < (int) keys.size(); ++i)
        {
            auto& k = keys[(size_t) i];
            const bool on = k.s && k.s->on && k.s->on(p), off = k.bypass && p.bypassed;
            auto fill = [&] { if (k.round) g.fillEllipse(k.r.reduced(K * 0.3f)); else g.fillRoundedRectangle(k.r.reduced(K * 0.25f), K * 1.6f); };
            if (on)  { g.setColour(red.withAlpha(0.62f)); fill(); }
            if (off) { g.setColour(juce::Colours::black.withAlpha(0.42f)); fill(); }
            if (pressed == i) { g.setColour(juce::Colours::black.withAlpha(0.22f)); fill(); }
        }
        for (auto& k : knobs)
        {
            const float a = juce::degreesToRadians(angleOf(k));
            g.setColour(k.dark ? juce::Colour(24, 24, 26) : juce::Colour(236, 236, 233));
            g.drawLine({ k.c.translated(std::sin(a) * 1.4f * K, -std::cos(a) * 1.4f * K), k.c.translated(std::sin(a) * 4.3f * K, -std::cos(a) * 4.3f * K) }, 0.6f * K);
        }
        for (auto& t : texts)
        {
            juce::String s = t.s ? t.s->text(p) : t.orig;
            if (focusKnob >= 0 && juce::Time::getMillisecondCounterHiRes() < focusUntil && &t == &texts.front()) s = knobText(knobs[(size_t) focusKnob]);
            g.setFont(sw::display(t.size * K * 1.25f));
            const auto r = juce::Rectangle<float>(80 * K, t.size * K * 1.6f).withCentre(t.c);
            for (auto [dx, al] : { std::pair { 1.2f, 0.12f }, { -1.2f, 0.12f }, { 0.0f, 1.0f } })
            { g.setColour(red.withAlpha(al)); g.drawText(s, r.translated(dx, 0), juce::Justification::centred); }
        }
    }
    juce::String knobText(const KnobUI& k)
    {
        auto* q = k.s ? par(p, k.s->param) : nullptr;
        return q ? q->getCurrentValueAsText().toUpperCase() : juce::String();
    }

    void mouseDown(const juce::MouseEvent& e) override
    {
        for (int i = 0; i < (int) keys.size(); ++i)
            if (keys[(size_t) i].r.contains(e.position))
            {
                pressed = i;
                if (keys[(size_t) i].bypass) p.setBypass(! p.bypassed);
                else if (auto* s = keys[(size_t) i].s; s && s->press) s->press(p);
                return;
            }
        for (int j = 0; j < (int) knobs.size(); ++j)
            if (knobs[(size_t) j].s && e.position.getDistanceFrom(knobs[(size_t) j].c) < 7 * K)
                if (auto* q = par(p, knobs[(size_t) j].s->param))
                { drag = j; dragV = q->getValue(); dragY = e.position.y; q->beginChangeGesture(); focusKnob = j; focusUntil = juce::Time::getMillisecondCounterHiRes() + 1400; return; }
    }
    void mouseDrag(const juce::MouseEvent& e) override
    {
        if (drag < 0) return;
        auto& k = knobs[(size_t) drag]; auto* q = par(p, k.s->param);
        float v = juce::jlimit(0.0f, 1.0f, dragV + (dragY - e.position.y) / (e.mods.isShiftDown() ? 600.0f : 150.0f));
        if (! k.s->detents.empty()) v = q->convertTo0to1(std::round(q->convertFrom0to1(v)));
        q->setValueNotifyingHost(v);
        focusUntil = juce::Time::getMillisecondCounterHiRes() + 1400;
    }
    void mouseUp(const juce::MouseEvent&) override
    {
        if (drag >= 0) if (auto* q = par(p, knobs[(size_t) drag].s->param)) q->endChangeGesture();
        drag = pressed = -1;
    }
    void mouseDoubleClick(const juce::MouseEvent& e) override
    {
        for (auto& k : knobs)
            if (k.s && e.position.getDistanceFrom(k.c) < 7 * K)
                if (auto* q = par(p, k.s->param)) q->setValueNotifyingHost(q->getDefaultValue());
    }
};

template <class P> juce::AudioProcessorEditor* HW<P>::createEditor() { return new Editor<P>(*this); }
} // namespace hwui

// One line per plugin: HW_ENTRY(Sway, sway3, hwui::Spec { knobs, keys, readouts })
#define HW_ENTRY(Class, NAME, ...)                                                          \
    juce::AudioProcessor* JUCE_CALLTYPE createPluginFilter()                                 \
    {                                                                                       \
        auto* p = new hwui::HW<Class>();                                                    \
        p->png = HWData::NAME##_alu_hw_png; p->pngSize = HWData::NAME##_alu_hw_pngSize;     \
        p->json = HWData::NAME##_hw_json; p->jsonSize = HWData::NAME##_hw_jsonSize;         \
        p->spec = __VA_ARGS__;                                                              \
        return p;                                                                           \
    }
