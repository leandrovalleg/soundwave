// SW Echo HW — test build: the Echo engine untouched, with the hardware-render UI (../echo3.py).
// Layers: background (taps/LEDs/readouts off), pressed keys, lit translucent keys; the rest is drawn live.
#include "Common.h"
#undef SW_ENTRY
#define SW_ENTRY(x)
#include "Echo.cpp"
#include "HWImages.h"

namespace hw {
constexpr float K = 900.0f / 216.0f;
inline juce::Point<float> px(float x, float y) { return { 450 + x * K, 280 - y * K }; }
inline juce::Rectangle<float> rect(float cx, float cy, float w, float h) { return juce::Rectangle<float>(w * K, h * K).withCentre(px(cx, cy)); }
inline juce::Point<float> knob(int j) { return px(-80 + j * 17.5f, -30); }
inline juce::Point<float> div(int i) { return px(28 + (i % 3) * 15.0f, -21 - (i / 3) * 21.0f); }
inline juce::Point<float> side(int k) { return px(84, -21 - k * 21.0f); }   // 0 = P-P, 1 = FREE
const juce::Rectangle<float> display = rect(50, 12, 40, 12);
const char* params[] { "time", "fb", "lc", "hc", "mix" };
const char* divName[] { "1/2", "1/4", "1/8", "1/8D", "1/8T", "1/16" };
const int divSync[] { 6, 1, 2, 3, 4, 5 };                                  // key -> Echo "sync" index
constexpr float TAP_MS = 75;                                                // repeats window: one column = 75 ms
}

struct EchoHW : Echo
{
    std::atomic<double> lastHit { -10 };
    float prevPeak = 0, phase = 0; double untilPluck = 0;

    void processBlock(juce::AudioBuffer<float>& buf, juce::MidiBuffer& midi) override
    {
        if (juce::JUCEApplicationBase::isStandaloneApp())   // no input in the test app: a pluck every 2 s
        {
            const double sr = getSampleRate();
            for (int i = 0; i < buf.getNumSamples(); ++i)
            {
                if (--untilPluck <= 0) untilPluck += 2 * sr, phase = 0;
                const float t = phase++ / (float) sr, s = t < 0.25f ? 0.5f * std::exp(-t * 30) * std::sin(t * 660 * juce::MathConstants<float>::twoPi) : 0;
                for (int c = 0; c < buf.getNumChannels(); ++c) buf.setSample(c, i, s);
            }
        }
        const float peak = buf.getMagnitude(0, buf.getNumSamples());
        if (peak > 0.2f && prevPeak < 0.1f) lastHit = juce::Time::getMillisecondCounterHiRes() / 1000.0;
        prevPeak = peak;
        Echo::processBlock(buf, midi);
    }
    juce::AudioProcessorEditor* createEditor() override;
};

struct HWEditor : juce::AudioProcessorEditor, juce::Timer
{
    EchoHW& p;
    juce::Image bg = juce::ImageCache::getFromMemory(HWImages::echo_layer_bg_png, HWImages::echo_layer_bg_pngSize);
    juce::Image down = juce::ImageCache::getFromMemory(HWImages::echo_layer_pressed_png, HWImages::echo_layer_pressed_pngSize);
    juce::Image lit = juce::ImageCache::getFromMemory(HWImages::echo_layer_lit_png, HWImages::echo_layer_lit_pngSize);
    int dragKnob = -1, pressedDiv = -1, pressedSide = -1, lastDiv = 2;
    float dragStartVal = 0, dragY = 0; double focusUntil = 0; juce::String readout;

    explicit HWEditor(EchoHW& proc) : juce::AudioProcessorEditor(proc), p(proc) { setSize(900, 560); startTimerHz(60); }
    void timerCallback() override { repaint(); }

    juce::RangedAudioParameter* par(const char* id) { return p.state.getParameter(id); }
    juce::RangedAudioParameter* knobPar(int j) { return par(hw::params[j]); }
    int sync() { return p.geti("sync"); }
    void setChoice(const char* id, int idx) { auto* q = par(id); q->beginChangeGesture(); q->setValueNotifyingHost(q->convertTo0to1((float) idx)); q->endChangeGesture(); }
    static double now() { return juce::Time::getMillisecondCounterHiRes() / 1000.0; }

    void layer(juce::Graphics& g, juce::Point<float> c, const juce::Image& src)
    {
        auto r = juce::Rectangle<float>(13 * hw::K, 13 * hw::K).withCentre(c);
        g.drawImage(src, (int) r.getX(), (int) r.getY(), (int) r.getWidth(), (int) r.getHeight(),
                    (int) (r.getX() * 2), (int) (r.getY() * 2), (int) (r.getWidth() * 2), (int) (r.getHeight() * 2));
    }
    static void glow(juce::Graphics& g, juce::Rectangle<float> r, juce::Colour col, float a)
    {
        g.setColour(col.withAlpha(0.25f * a)); g.fillRoundedRectangle(r.expanded(r.getWidth() * 0.9f, 1.5f), r.getWidth());
        g.setColour(col.withAlpha(a)); g.fillRoundedRectangle(r, 0.3f * hw::K);
        g.setColour(juce::Colours::white.withAlpha(0.45f * a)); g.fillRoundedRectangle(r.reduced(r.getWidth() * 0.3f, r.getHeight() * 0.15f), 1);
    }

    void paint(juce::Graphics& g) override
    {
        const auto red = juce::Colour(255, 48, 28), ink = juce::Colour(30, 30, 32);
        g.setImageResamplingQuality(juce::Graphics::highResamplingQuality);
        g.drawImage(bg, getLocalBounds().toFloat());
        const int s = sync(); const bool pp = p.geti("pp") == 1;
        if (pp) layer(g, hw::side(0), lit);
        if (s == 0) layer(g, hw::side(1), lit);
        if (pressedSide >= 0) layer(g, hw::side(pressedSide), down);
        if (pressedDiv >= 0) layer(g, hw::div(pressedDiv), down);

        // ---- division LEDs ----
        for (int i = 0; i < 6; ++i)
        {
            const auto c = hw::div(i).translated(4.6f * hw::K, -7.6f * hw::K);
            const bool on = hw::divSync[i] == s;
            g.setColour(on ? red.withAlpha(0.3f) : juce::Colours::transparentBlack); g.fillEllipse(juce::Rectangle<float>(4.5f * hw::K, 4.5f * hw::K).withCentre(c));
            g.setColour(on ? red : juce::Colour(40, 18, 16)); g.fillEllipse(juce::Rectangle<float>(1.5f * hw::K, 1.5f * hw::K).withCentre(c));
        }

        // ---- repeats window: taps at n * delay, height fb^n, flashing as each repeat passes ----
        const float ms = p.delayMs(), fb = p.get("fb") / 100.0f, since = (float) (now() - p.lastHit);
        for (int col = 0; col < 40; ++col)
        {
            const float x = -88 + col * 4.2f;
            g.setColour(juce::Colour(42, 14, 12)); g.fillRoundedRectangle(hw::rect(x, 38, 1.4f, 1.4f), 0.3f * hw::K);
        }
        for (int n = 0; n < 40; ++n)
        {
            const float t = n * ms, col = t / hw::TAP_MS; if (col > 39.5f) break;
            const float amp = std::pow(fb, (float) n); if (amp < 0.03f) break;
            const float dt = since - t * 0.001f, flash = dt >= 0 && dt < 0.6f ? std::exp(-dt * 6) : 0;
            const float h = 2 + 13 * amp;
            glow(g, hw::rect(-88 + col * 4.2f, 38, 1.4f, h), red, 0.35f + 0.65f * juce::jmax(amp * 0.6f, flash));
        }

        // ---- knob indicators ----
        for (int j = 0; j < 5; ++j)
        {
            const float a = juce::degreesToRadians(-135 + 270 * knobPar(j)->getValue());
            const auto c = hw::knob(j);
            g.setColour(j == 4 ? ink : juce::Colour(235, 235, 232));
            g.drawLine({ c.translated(std::sin(a) * 1.4f * hw::K, -std::cos(a) * 1.4f * hw::K), c.translated(std::sin(a) * 4.3f * hw::K, -std::cos(a) * 4.3f * hw::K) }, 0.6f * hw::K);
        }

        // ---- printed status line + display ----
        const juce::String syncTxt = s == 0 ? "FREE" : hw::divName[std::find(hw::divSync, hw::divSync + 6, s) - hw::divSync];
        g.setColour(ink); g.setFont(sw::mono(2.2f * hw::K * 1.25f, true, 0.05f));
        g.drawText(syncTxt + "  \xc2\xb7  " + juce::String((int) std::round(ms)) + " MS  \xc2\xb7  FB " + juce::String((int) std::round(fb * 100)) + " %",
                   hw::rect(42, 51.5f, 80, 4), juce::Justification::centredRight);
        const auto txt = now() < focusUntil && readout.isNotEmpty() ? readout : juce::String((int) std::round(ms));
        g.setFont(sw::display(7.2f * hw::K * 1.25f));
        for (auto [dx, al] : { std::pair { 1.5f, 0.12f }, { -1.5f, 0.12f }, { 0.0f, 1.0f } })
        { g.setColour(red.withAlpha(al)); g.drawText(txt, hw::display.translated(dx, 0), juce::Justification::centred); }
    }

    void mouseDown(const juce::MouseEvent& e) override
    {
        const auto m = e.position;
        auto hit = [&](juce::Point<float> c) { return juce::Rectangle<float>(11.5f * hw::K, 11.5f * hw::K).withCentre(c).contains(m); };
        for (int i = 0; i < 6; ++i)
            if (hit(hw::div(i))) { pressedDiv = i; lastDiv = hw::divSync[i]; setChoice("sync", lastDiv); return; }
        if (hit(hw::side(0))) { pressedSide = 0; setChoice("pp", p.geti("pp") ? 0 : 1); return; }
        if (hit(hw::side(1))) { pressedSide = 1; setChoice("sync", sync() == 0 ? lastDiv : 0); return; }
        for (int j = 0; j < 5; ++j)
            if (m.getDistanceFrom(hw::knob(j)) < 7 * hw::K)
            {
                if (j == 0 && sync() != 0) setChoice("sync", 0);   // turning TIME takes the echo off the grid
                dragKnob = j; dragStartVal = knobPar(j)->getValue(); dragY = m.y; knobPar(j)->beginChangeGesture(); show(j); return;
            }
    }
    void mouseDrag(const juce::MouseEvent& e) override
    {
        if (dragKnob < 0) return;
        const float v = juce::jlimit(0.0f, 1.0f, dragStartVal + (dragY - e.position.y) / (e.mods.isShiftDown() ? 600.0f : 150.0f));
        knobPar(dragKnob)->setValueNotifyingHost(v); show(dragKnob);
    }
    void mouseUp(const juce::MouseEvent&) override
    {
        if (dragKnob >= 0) knobPar(dragKnob)->endChangeGesture();
        dragKnob = pressedDiv = pressedSide = -1;
    }
    void mouseDoubleClick(const juce::MouseEvent& e) override
    {
        for (int j = 0; j < 5; ++j)
            if (e.position.getDistanceFrom(hw::knob(j)) < 7 * hw::K) knobPar(j)->setValueNotifyingHost(knobPar(j)->getDefaultValue());
    }
    void show(int j)
    {
        auto* q = knobPar(j); const float v = q->convertFrom0to1(q->getValue());
        readout = j == 2 || j == 3 ? (v >= 1000 ? juce::String(v / 1000, 1) + "K" : juce::String((int) v)) : juce::String((int) std::round(v));
        focusUntil = now() + 1.4;
    }
};

juce::AudioProcessorEditor* EchoHW::createEditor() { return new HWEditor(*this); }
juce::AudioProcessor* JUCE_CALLTYPE createPluginFilter() { return new EchoHW(); }
