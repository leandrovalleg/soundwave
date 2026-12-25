// SW Pulse HW — test build: the Pulse engine untouched, with a hardware-render UI.
// Layers: Blender background (LEDs off) + "pressed" render cropped per pad/button; LEDs, knob
// indicators and the BPM display are drawn live. Geometry in mm, same numbers as ../pulse3.py.
#include "Common.h"
#undef SW_ENTRY
#define SW_ENTRY(x)
#include "Pulse.cpp"
#include "HWImages.h"

namespace hw {
constexpr float K = 900.0f / 216.0f;                       // px per mm (1x); the render is 2x
inline juce::Point<float> px(float x, float y) { return { 450 + x * K, 280 - y * K }; }
inline juce::Rectangle<float> rect(float cx, float cy, float w, float h) { return juce::Rectangle<float>(w * K, h * K).withCentre(px(cx, cy)); }

constexpr float GX = -6, GY = 35, P = 3, HR = 1.05f; constexpr int COLS = 58, ROWS = 12;
inline juce::Point<float> hole(int c, int r) { return px(GX - COLS * P / 2 + P * (c + 0.5f), GY - ROWS * P / 2 + P * (r + 0.5f)); }
inline juce::Point<float> pad(int i)  { return px(-82 + (i % 4) * 18.5f, -20 - (i / 4) * 22.0f); }
inline juce::Point<float> knob(int j) { return px(6 + j * 17.5f, -30); }
inline juce::Point<float> button(int k) { return px(84, -21 - k * 21.0f); }
const juce::Rectangle<float> display = rect(46, 4, 40, 12), wheel = rect(95, -2.5f, 9, 28);
const char* params[] { "_tune", "_dec", "_tone", "_lvl" };
}

struct PulseHW : Pulse
{
    const char* pat[8] { "x...x...x...x...", "....x.......x...", "..x...x...x...x.", "x.x.x.x.x.x.x.x.",
                         "..............x.", "......x.....x...", "...x.......x....", ".x.....x..x....." };
    std::atomic<unsigned> hits { 0 };
    std::atomic<bool> playing { false };
    std::atomic<int> step { 0 };
    std::atomic<float> meter[8] {};
    double untilStep = 0;

    void processBlock(juce::AudioBuffer<float>& buf, juce::MidiBuffer& midi) override
    {
        for (auto h = hits.exchange(0), i = 0u; i < 8; ++i)
            if (h & (1u << i)) { midi.addEvent(juce::MidiMessage::noteOn(1, 36 + (int) i, 1.0f), 0); meter[i] = 1; }
        if (playing)
        {
            const double per = getSampleRate() * 60.0 / 120.0 / 4.0;   // 16ths at 120 BPM
            for (int s = 0; s < buf.getNumSamples(); ++s)
                if (--untilStep <= 0)
                {
                    untilStep += per; const int st = (step + 1) % 16; step = st;
                    for (int v = 0; v < 8; ++v)
                        if (pat[v][st] == 'x') { midi.addEvent(juce::MidiMessage::noteOn(1, 36 + v, 0.9f), s); meter[v] = 1; }
                }
        }
        Pulse::processBlock(buf, midi);
    }
    juce::AudioProcessorEditor* createEditor() override;
};

struct HWEditor : juce::AudioProcessorEditor, juce::Timer
{
    PulseHW& p;
    juce::Image bg = juce::ImageCache::getFromMemory(HWImages::layer_bg_png, HWImages::layer_bg_pngSize);
    juce::Image down = juce::ImageCache::getFromMemory(HWImages::layer_pressed_png, HWImages::layer_pressed_pngSize);
    juce::Image lit = juce::ImageCache::getFromMemory(HWImages::layer_lit_png, HWImages::layer_lit_pngSize);
    int voice = 0, pressedPad = -1, pressedBtn = -1, dragKnob = -1; bool dragWheel = false;
    float dragStartVal = 0, dragY = 0; double focusUntil = 0; juce::String readout;
    float meters[8] {};

    explicit HWEditor(PulseHW& proc) : juce::AudioProcessorEditor(proc), p(proc) { setSize(900, 560); startTimerHz(60); }
    void timerCallback() override { repaint(); }

    juce::RangedAudioParameter* par(int j) { return p.state.getParameter(pulse::pads[voice] + hw::params[j]); }
    juce::RangedAudioParameter* gain() { return p.state.getParameter("gain"); }
    static double now() { return juce::Time::getMillisecondCounterHiRes() / 1000.0; }

    void layer(juce::Graphics& g, juce::Rectangle<float> r, const juce::Image* src = nullptr)   // copy a region of another render
    {
        g.drawImage(src ? *src : down, (int) r.getX(), (int) r.getY(), (int) r.getWidth(), (int) r.getHeight(),
                    (int) (r.getX() * 2), (int) (r.getY() * 2), (int) (r.getWidth() * 2), (int) (r.getHeight() * 2));
    }
    void led(juce::Graphics& g, juce::Point<float> c, juce::Colour col, float a = 1)
    {
        const float r = hw::HR * hw::K;
        g.setGradientFill(juce::ColourGradient(col.withAlpha(0.55f * a), c, col.withAlpha(0.0f), c.translated(r * 1.5f, 0), true));
        g.fillEllipse(juce::Rectangle<float>(r * 3, r * 3).withCentre(c));
        g.setColour(col.withAlpha(a)); g.fillEllipse(juce::Rectangle<float>(r * 1.5f, r * 1.5f).withCentre(c));
        g.setColour(juce::Colours::white.withAlpha(0.6f * a)); g.fillEllipse(juce::Rectangle<float>(r * 0.7f, r * 0.7f).withCentre(c));
    }

    void paint(juce::Graphics& g) override
    {
        g.setImageResamplingQuality(juce::Graphics::highResamplingQuality);
        g.drawImage(bg, getLocalBounds().toFloat());
        if (pressedPad >= 0) layer(g, juce::Rectangle<float>(17.5f * hw::K, 17.5f * hw::K).withCentre(hw::pad(pressedPad)));
        // translucent PLAY/STOP: the lit one shows the transport state, pressed overrides
        const int litBtn = p.playing ? 0 : 1;
        layer(g, juce::Rectangle<float>(13 * hw::K, 13 * hw::K).withCentre(hw::button(litBtn)), &lit);
        if (pressedBtn >= 0) layer(g, juce::Rectangle<float>(13 * hw::K, 13 * hw::K).withCentre(hw::button(pressedBtn)));

        const auto red = juce::Colour(255, 48, 28), white = juce::Colour(255, 240, 222);
        // ---- grille LEDs ----
        const bool focus = now() < focusUntil;
        for (int v = 0; v < 8; ++v) meters[v] = juce::jmax(meters[v] * 0.9f, p.meter[v].exchange(0));
        if (focus)
        {   // voice shape: envelope (decay) x oscillation (tune) + grain (tone), height (level)
            auto v01 = [&](int j) { return par(j)->getValue(); };
            const float tune = v01(0), dec = v01(1), tone = v01(2), lvl = v01(3), t = (float) now();
            juce::Random rnd(7);
            for (int c = 0; c < hw::COLS; ++c)
            {
                const float x = c / (float) hw::COLS, env = std::exp(-x / (0.04f + dec * 0.5f));
                const float s = std::sin((x * (6 + tune * 40) - t * 3) * juce::MathConstants<float>::twoPi) + (rnd.nextFloat() - 0.5f) * tone * 1.4f;
                const float y = 5.5f + s * env * (0.45f + lvl * 0.55f) * 5.2f;
                for (int r = 0; r < hw::ROWS; ++r)
                    if (std::abs(r - y) < 0.6f) led(g, hw::hole(c, r), c < 6 ? red : white);
                    else if ((r - 5.5f) * (y - 5.5f) > 0 && std::abs(r - 5.5f) < std::abs(y - 5.5f)) led(g, hw::hole(c, r), white, 0.25f);
            }
        }
        else
        {
            const int st = p.step;
            for (int v = 0; v < 8; ++v)
            {
                for (int s = 0; s < 16; ++s)
                    if (p.pat[v][s] == 'x') led(g, hw::hole(9 + s * 3, hw::ROWS - 3 - v), (p.playing && s == st) ? red : white, v == voice ? 1.0f : 0.75f);
                for (int c = 0; c < (int) std::round(meters[v] * 4); ++c) led(g, hw::hole(1 + c, hw::ROWS - 3 - v), red);
            }
            if (p.playing) for (int r = 1; r < hw::ROWS - 1; ++r) if (r % 2) led(g, hw::hole(9 + st * 3, r), red, 0.35f);
            led(g, hw::hole(9 + st * 3, 0), red);
        }
        // ---- run LED, selected-voice LED ----
        if (p.playing && (p.step / 4) % 2 == 0) led(g, hw::px(90, -11.5f), red);
        led(g, hw::px(-82 + (voice % 4) * 18.5f + 3.2f, -20 - (voice / 4) * 22.0f - 10.6f), red, 0.9f);
        // ---- knob indicators (painted line on the machined cap) ----
        for (int j = 0; j < 4; ++j)
        {
            const float a = juce::degreesToRadians(-135 + 270 * par(j)->getValue());
            const auto c = hw::knob(j);
            juce::Line<float> l(c.translated(std::sin(a) * 1.4f * hw::K, -std::cos(a) * 1.4f * hw::K),
                                c.translated(std::sin(a) * 4.3f * hw::K, -std::cos(a) * 4.3f * hw::K));
            g.setColour(j < 2 ? juce::Colour(20, 20, 22) : juce::Colour(235, 235, 232));
            g.drawLine(l, 0.6f * hw::K);
        }
        // ---- printed voice label (same ink + face as the render) ----
        g.setColour(juce::Colour(30, 30, 32)); g.setFont(sw::mono(2.2f * hw::K * 1.25f, true, 0.05f));
        g.drawText("VOICE " + juce::String(voice + 1).paddedLeft('0', 2) + " / " + juce::String(pulse::names[voice]).toUpperCase(),
                   hw::rect(30, -14.5f, 60, 4).withX(hw::px(0, 0).x), juce::Justification::centredLeft);
        // ---- BPM / value display ----
        const auto txt = focus && readout.isNotEmpty() ? readout : juce::String("120.0");
        g.setFont(sw::display(7.2f * hw::K * 1.25f));
        for (auto [dx, al] : { std::pair { 1.5f, 0.12f }, { -1.5f, 0.12f }, { 0.0f, 1.0f } })
        { g.setColour(red.withAlpha(al)); g.drawText(txt, hw::display.translated(dx, 0), juce::Justification::centred); }
    }

    void mouseDown(const juce::MouseEvent& e) override
    {
        const auto m = e.position;
        for (int i = 0; i < 8; ++i)
            if (m.getDistanceFrom(hw::pad(i)) < 8 * hw::K && std::abs(m.x - hw::pad(i).x) < 7.5f * hw::K && std::abs(m.y - hw::pad(i).y) < 7.5f * hw::K)
            { pressedPad = i; voice = i; p.hits |= 1u << i; focusUntil = now() + 1.2; readout = juce::String(pulse::names[i]).toUpperCase().substring(0, 5); return; }
        for (int k = 0; k < 2; ++k)
            if (juce::Rectangle<float>(11.5f * hw::K, 11.5f * hw::K).withCentre(hw::button(k)).contains(m))
            { pressedBtn = k; if (k == 0) { p.playing = true; } else { p.playing = false; p.step = 0; } return; }
        for (int j = 0; j < 4; ++j)
            if (m.getDistanceFrom(hw::knob(j)) < 7 * hw::K)
            { dragKnob = j; dragStartVal = par(j)->getValue(); dragY = m.y; par(j)->beginChangeGesture(); show(j); return; }
        if (hw::wheel.contains(m)) { dragWheel = true; dragStartVal = gain()->getValue(); dragY = m.y; gain()->beginChangeGesture(); }
    }
    void mouseDrag(const juce::MouseEvent& e) override
    {
        const float v = juce::jlimit(0.0f, 1.0f, dragStartVal + (dragY - e.position.y) / (e.mods.isShiftDown() ? 600.0f : 150.0f));
        if (dragKnob >= 0) { par(dragKnob)->setValueNotifyingHost(v); show(dragKnob); }
        if (dragWheel) { gain()->setValueNotifyingHost(v); readout = juce::String(gain()->convertFrom0to1(v), 1) + "dB"; focusUntil = now() + 1.2; }
    }
    void mouseUp(const juce::MouseEvent&) override
    {
        if (dragKnob >= 0) par(dragKnob)->endChangeGesture();
        if (dragWheel) gain()->endChangeGesture();
        dragKnob = pressedPad = pressedBtn = -1; dragWheel = false;
    }
    void mouseDoubleClick(const juce::MouseEvent& e) override
    {
        for (int j = 0; j < 4; ++j)
            if (e.position.getDistanceFrom(hw::knob(j)) < 7 * hw::K) par(j)->setValueNotifyingHost(par(j)->getDefaultValue());
    }
    void show(int j)
    {
        auto* q = par(j); const float v = q->convertFrom0to1(q->getValue());
        readout = j == 0 ? juce::String(v, 2) + "x" : j == 1 ? juce::String(v, 2) + "s" : j == 2 ? juce::String((int) std::round(v * 100)) + "%" : juce::String(v, 1) + "dB";
        focusUntil = now() + 1.4;
    }
};

juce::AudioProcessorEditor* PulseHW::createEditor() { return new HWEditor(*this); }
juce::AudioProcessor* JUCE_CALLTYPE createPluginFilter() { return new PulseHW(); }
