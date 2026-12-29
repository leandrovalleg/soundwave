// Generic hardware-render editor for the SoundWave HW test builds.
// Each plugin gets: <name>3_alu_hw.png (top-down render, 8 px/mm, indicators + readout text hidden) and
// <name>3_hw.json (knob / key / readout geometry in mm, exported by pulse3.py SHOT "hw").
// A small Spec per plugin maps the printed labels to real parameters; everything else is generic.
#pragma once
#include "Common.h"
#include <map>
#include <set>

namespace hwui
{
using Act = std::function<void(SWEffect&)>;
using On  = std::function<bool(SWEffect&)>;

struct Dot { float x, y, w, h, u, v; int col, row, ncol, nrow; juce::String n; juce::Colour c; };   // u,v: 0..1 inside its group (v up)
struct Ctx
{
    SWEffect& p; double t; float in, out;              // t in s; in / out: smoothed peak (dB)
    float K; std::function<juce::Point<float>(float, float)> px; int sel;
    const std::vector<Dot>* dots = nullptr;            // every screen dot (for full-matrix drawing)
};
inline const juce::Colour RED { 255, 34, 18 }, WHITE { 255, 246, 236 }, OFF {};
using Anim  = std::function<juce::Colour(const Dot&, Ctx&)>;          // transparent = unlit
using Extra = std::function<void(juce::Graphics&, Ctx&)>;
inline void glowDot(juce::Graphics& g, juce::Rectangle<float> r, juce::Colour c, bool round)
{
    const float a = c.getFloatAlpha();
    g.setColour(c.withAlpha(0.22f * a));
    if (round) g.fillEllipse(r.expanded(r.getWidth() * 0.7f)); else g.fillRoundedRectangle(r.expanded(r.getWidth() * 0.6f), r.getWidth());
    g.setColour(c);
    if (round) g.fillEllipse(r); else g.fillRoundedRectangle(r, r.getWidth() * 0.22f);
    g.setColour(juce::Colours::white.withAlpha(0.45f * a));
    if (round) g.fillEllipse(r.reduced(r.getWidth() * 0.3f)); else g.fillRoundedRectangle(r.reduced(r.getWidth() * 0.3f), 1);
}
inline float db(float lin) { return juce::Decibels::gainToDecibels(lin, -90.0f); }
inline float lfo(int shape, double ph)                // -1..1: 0 sine, 1 triangle, 2 square
{
    ph -= std::floor(ph);
    return shape == 1 ? (float) (ph < 0.5 ? 4 * ph - 1 : 3 - 4 * ph) : shape == 2 ? (ph < 0.5 ? 1.0f : -1.0f) : (float) std::sin(ph * juce::MathConstants<double>::twoPi);
}

// last 2048 output samples (mono), written by the audio thread; read racily by the UI (fine for a display)
struct Scope { std::array<float, 2048> scopeRing {}; std::atomic<int> scopeW { 0 }; virtual ~Scope() = default; };
// dB per column, columns log-spaced lo..hi Hz, from the output ring (0 dB = full-scale sine)
inline void spectrum(SWEffect& p, float* out, int n, float lo = 30, float hi = 16000)
{
    std::fill(out, out + n, -90.0f);
    auto* s = dynamic_cast<Scope*>(&p); if (s == nullptr) return;
    static juce::dsp::FFT fft(11); static juce::dsp::WindowingFunction<float> win(2048, juce::dsp::WindowingFunction<float>::hann, false);
    std::array<float, 4096> d {}; const int w = s->scopeW;
    for (int i = 0; i < 2048; ++i) d[(size_t) i] = s->scopeRing[(size_t) ((w + i) & 2047)];
    win.multiplyWithWindowingTable(d.data(), 2048); fft.performFrequencyOnlyForwardTransform(d.data());
    const float sr = p.getSampleRate() > 0 ? (float) p.getSampleRate() : 48000.0f;
    for (int j = 0; j < n; ++j)
    {
        const int b0 = juce::jlimit(1, 1023, (int) (lo * std::pow(hi / lo, j / (float) n) / sr * 2048));
        const int b1 = juce::jlimit(b0 + 1, 1024, (int) (lo * std::pow(hi / lo, (j + 1) / (float) n) / sr * 2048));
        float m = 0; for (int b = b0; b < b1; ++b) m = juce::jmax(m, d[(size_t) b]);
        out[j] = db(m / 512);
    }
}
// a dot-matrix screen rebuilt from its exported dots (any subset): bounding box + pitch, drawn cell by cell
struct Grid
{
    float x0 = 0, y0 = 0, px = 1, py = 1, size = 1; int cols = 0, rows = 0;
    juce::Point<float> at(int c, int r) const { return { x0 + c * px, y0 + r * py }; }   // r = 0 bottom
};
inline Grid gridOf(const Ctx& c, const juce::String& name, float xmin = -1e9f, float xmax = 1e9f, float ymin = -1e9f)
{
    std::set<int> xs, ys; Grid G;
    for (auto& d : *c.dots) if (d.n == name && d.x >= xmin && d.x <= xmax && d.y >= ymin) { xs.insert((int) std::round(d.x * 10)); ys.insert((int) std::round(d.y * 10)); G.size = d.w; }
    if (xs.empty()) return G;
    auto pitch = [](const std::set<int>& v) { int m = 1 << 30; for (auto a = v.begin(), b = std::next(a); b != v.end(); ++a, ++b) if (*b - *a >= 3) m = juce::jmin(m, *b - *a); return m == 1 << 30 ? 10 : m; };
    G.px = pitch(xs) / 10.0f; G.py = pitch(ys) / 10.0f; G.x0 = *xs.begin() / 10.0f; G.y0 = *ys.begin() / 10.0f;
    G.cols = (int) std::round((*xs.rbegin() - *xs.begin()) / 10.0f / G.px) + 1; G.rows = (int) std::round((*ys.rbegin() - *ys.begin()) / 10.0f / G.py) + 1;
    return G;
}
inline void drawGrid(juce::Graphics& g, Ctx& c, const Grid& G, std::function<juce::Colour(int col, int row)> f)   // unlit = dark body
{
    for (int i = 0; i < G.cols; ++i) for (int r = 0; r < G.rows; ++r)
    {
        const auto rc = juce::Rectangle<float>(G.size * c.K, G.size * c.K).withCentre(c.px(G.at(i, r).x, G.at(i, r).y));
        if (auto col = f(i, r); col.getAlpha() > 0) glowDot(g, rc, col, false);
        else { g.setColour(juce::Colour(30, 26, 26)); g.fillRoundedRectangle(rc, rc.getWidth() * 0.22f); }
    }
}
// a line plot on a grid: rows lit between neighbouring targets so the trace stays continuous
inline void drawTrace(juce::Graphics& g, Ctx& c, const Grid& G, std::function<float(float u)> y01, juce::Colour col)
{
    std::vector<int> t((size_t) G.cols);
    for (int i = 0; i < G.cols; ++i) t[(size_t) i] = (int) std::round(juce::jlimit(0.0f, 1.0f, y01(G.cols > 1 ? i / (G.cols - 1.0f) : 0)) * (G.rows - 1));
    drawGrid(g, c, G, [&](int i, int r)
    {
        const int a = t[(size_t) i], b = i > 0 ? t[(size_t) i - 1] : a;
        return r >= juce::jmin(a, b) && r <= juce::jmax(a, b) ? col : OFF;
    });
}

struct Spec
{
    struct Knob    { juce::String label, param; std::vector<float> detents = {}; std::function<juce::String(SWEffect&)> pfn = {}; };   // detents: selector angles (deg); pfn: param chosen live
    struct Key     { juce::String label; Act press; On on; bool dark = false; };  // round key named "" / BYPASS = bypass; dark: "on" = pressed-darker
    struct Readout { juce::String orig; std::function<juce::String(SWEffect&)> text; };
    std::vector<Knob> knobs; std::vector<Key> keys; std::vector<Readout> readouts;
    Anim anim = {}; Extra extra = {};                 // live screens: per-dot colour, plus free drawing on top
};

inline Spec with(Spec s, Anim a, Extra e = {}) { s.anim = std::move(a); s.extra = std::move(e); return s; }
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
inline juce::String hzTxt(float v) { return v >= 995 ? juce::String(v / 1000, 1) + " KHZ" : juce::String((int) std::round(v)) + " HZ"; }

// Wrapper: the engine untouched, plus a saved BYPASS for the round frosted button.
template <class P>
struct HW : P, Scope
{
    std::atomic<bool> bypassed { false };
    std::atomic<unsigned> hits { 0 };   // synth pads: note-ons 36 + i injected on the next block
    std::atomic<int> sel { 0 };         // UI selection shared by keys / knobs (e.g. PULSE pad)
    std::atomic<float> inPk { 0 }, outPk { 0 };       // block peaks for the meters / screens
    Spec spec;
    const char *png = nullptr, *json = nullptr, *pngDown = nullptr, *pngLit = nullptr; int pngSize = 0, jsonSize = 0, pngDownSize = 0, pngLitSize = 0;

    void processBlock(juce::AudioBuffer<float>& b, juce::MidiBuffer& m) override
    {
        for (auto h = hits.exchange(0), i = 0u; i < 12; ++i) if (h & (1u << i)) m.addEvent(juce::MidiMessage::noteOn(1, 36 + (int) i, 1.0f), 0);
        const int nIn = P::getBusCount(true) > 0 ? P::getChannelCountOfBus(true, 0) : 0;   // main input only: a sidechain bus must not move the meters
        float in = 0; for (int c = 0; c < juce::jmin(nIn, b.getNumChannels()); ++c) in = juce::jmax(in, b.getMagnitude(c, 0, b.getNumSamples()));
        inPk = juce::jmax(inPk.load(), in);
        if (bypassed) { if (P::getTotalNumInputChannels() == 0) b.clear(); m.clear(); outPk = juce::jmax(outPk.load(), in); return; }
        P::processBlock(b, m);
        for (int i = 0, w0 = scopeW; i < b.getNumSamples(); ++i) scopeRing[(size_t) ((w0 + i) & 2047)] = b.getSample(0, i);
        scopeW = (scopeW + b.getNumSamples()) & 2047;
        float out = 0; for (int c = 0; c < juce::jmin(P::getMainBusNumOutputChannels(), b.getNumChannels()); ++c) out = juce::jmax(out, b.getMagnitude(c, 0, b.getNumSamples()));
        outPk = juce::jmax(outPk.load(), out);
    }
    void setBypass(bool on) { bypassed = on; P::state.state.setProperty("hwbyp", on, nullptr); }
    void setStateInformation(const void* d, int n) override { P::setStateInformation(d, n); bypassed = (bool) P::state.state.getProperty("hwbyp", false); }
    juce::AudioProcessorEditor* createEditor() override;
};

template <class P>
struct Editor : juce::AudioProcessorEditor, juce::Timer
{
    HW<P>& p;
    juce::Image img, imgDown, imgLit;   // background, every key pressed, every key on: keys are cropped from these
    float K = 4, cx = 0, cy = 0, baseW = 1, baseH = 1; bool ready = false;   // drawing happens in base (1x) coordinates, scaled to the window
    struct KnobUI { juce::Point<float> c; bool dark; const Spec::Knob* s; bool hidden = false; };
    struct KeyUI  { juce::Rectangle<float> r; bool round; const Spec::Key* s; bool bypass; };
    struct TextUI { juce::Point<float> c; float size; juce::String orig; const Spec::Readout* s; bool ink = false; juce::String align; };
    std::vector<KnobUI> knobs; std::vector<KeyUI> keys; std::vector<TextUI> texts; std::vector<Dot> dots;
    float inS = 0, outS = 0; double t0 = juce::Time::getMillisecondCounterHiRes() / 1000.0;
    int drag = -1, pressed = -1, lastPressed = -1; double pressUntil = 0; float dragV = 0, dragY = 0; double focusUntil = 0; int focusKnob = -1;

    explicit Editor(HW<P>& proc) : juce::AudioProcessorEditor(proc), p(proc)
    {
        img = juce::ImageCache::getFromMemory(p.png, p.pngSize);
        imgDown = juce::ImageCache::getFromMemory(p.pngDown, p.pngDownSize);
        imgLit = juce::ImageCache::getFromMemory(p.pngLit, p.pngLitSize);
        auto J = juce::JSON::parse(juce::String::fromUTF8(p.json, p.jsonSize));
        K = (float) J["pxmm"]; cx = (float) J["cx"]; cy = (float) J["cy"];
        baseW = std::round((float) J["w"] * K); baseH = std::round((float) J["h"] * K);
        setResizable(true, true);                                   // drag the corner: same proportions, 60%..200%
        setResizeLimits((int) (baseW * 0.6f), (int) (baseH * 0.6f), (int) (baseW * 2), (int) (baseH * 2));
        getConstrainer()->setFixedAspectRatio(baseW / baseH);
        const float sc = (float) p.state.state.getProperty("hwscale", 1.0f);
        setSize((int) std::round(baseW * sc), (int) std::round(baseH * sc));
        auto find = [](auto& v, const juce::String& l) -> decltype(&v[0]) { for (auto& e : v) if (e.label == l) return &e; return nullptr; };
        std::map<juce::String, int> seen;   // repeated names (PRISM bands): "FREQ#2" = third FREQ knob, else plain "FREQ"
        for (auto& k : *J["knobs"].getArray())
        {
            const auto l = k["label"].toString(); const int n = seen[l]++;
            auto* s = find(p.spec.knobs, l + "#" + juce::String(n)); if (! s) s = find(p.spec.knobs, l);
            knobs.push_back({ pos(k["x"], k["y"]), (bool) k["dark"], s });
        }
        for (auto& s : p.spec.knobs)        // "@x,y": a control the JSON has no indicator for (thumbwheels): invisible drag zone
            if (s.label.startsWith("@"))
                knobs.push_back({ pos(s.label.substring(1).upToFirstOccurrenceOf(",", false, false).getFloatValue(),
                                      s.label.fromFirstOccurrenceOf(",", false, false).getFloatValue()), false, &s, true });
        auto& ka = *J["keys"].getArray();
        auto rank = [&](const juce::var& k)   // "pad#3": 4th of its kind in reading order (rows top-down, then left-right)
        {
            int n = 0; auto row = [](const juce::var& v) { return (int) std::round(-(float) v["y"] / 3); };
            for (auto& o : ka)
                if (o["kind"] == k["kind"] && (row(o) < row(k) || (row(o) == row(k) && (float) o["x"] < (float) k["x"]))) ++n;
            return n;
        };
        for (auto& k : ka)
        {
            const bool round = k["round"], byp = round && (k["label"].toString().isEmpty() || k["label"].toString() == "BYPASS") && k["legend"].toString().isEmpty();
            const auto* s = find(p.spec.keys, k["kind"].toString() + "#" + juce::String(rank(k)));
            const auto l = k["legend"].toString().isNotEmpty() ? k["legend"].toString() : k["label"].toString(); const int n = seen["key:" + l]++;
            if (! s) s = find(p.spec.keys, l + "#" + juce::String(n));
            if (! s) s = find(p.spec.keys, l);
            keys.push_back({ rect(k["x"], k["y"], k["w"], k["h"]), round, s, byp && ! s });
        }
        // ---- screen dots: every LED / dot the render had (and every grille hole), drawn live ----
        if (auto* G = J["grille"].getDynamicObject())
        {
            const float gx = G->getProperty("x"), gy = G->getProperty("y"), pp = G->getProperty("p"); const int C = G->getProperty("cols"), R = G->getProperty("rows");
            for (int c = 0; c < C; ++c) for (int r = 0; r < R; ++r)
                dots.push_back({ gx - C * pp / 2 + pp * (c + 0.5f), gy - R * pp / 2 + pp * (r + 0.5f), 1.45f, 1.45f, 0, 0, 0, 0, 0, 0, "led", {} });
        }
        if (auto* da = J["dots"].getArray()) for (auto& d : *da)
        {
            juce::Colour c; if (auto* a = d["c"].getArray()) c = juce::Colour::fromFloatRGBA((float) (*a)[0], (float) (*a)[1], (float) (*a)[2], 1.0f);
            Dot o { (float) d["x"], (float) d["y"], (float) d["w"], (float) d["h"], 0, 0, 0, 0, 0, 0, d["n"].toString(), c };
            bool merged = false;
            if (o.n == "led") for (auto& h : dots) if (h.n == "led" && std::abs(h.x - o.x) < 0.5f && std::abs(h.y - o.y) < 0.5f) { h.c = c; merged = true; }
            if (! merged) dots.push_back(o);
        }
        std::map<juce::String, std::pair<std::set<int>, std::set<int>>> grid;   // distinct columns / rows per group (0.1 mm)
        for (auto& d : dots) { grid[d.n].first.insert((int) std::round(d.x * 10)); grid[d.n].second.insert((int) std::round(d.y * 10)); }
        for (auto& d : dots)
        {
            auto& [xs, ys] = grid[d.n];
            d.col = (int) std::distance(xs.begin(), xs.find((int) std::round(d.x * 10))); d.ncol = (int) xs.size();
            d.row = (int) std::distance(ys.begin(), ys.find((int) std::round(d.y * 10))); d.nrow = (int) ys.size();
            d.u = d.ncol > 1 ? d.col / (d.ncol - 1.0f) : 0.5f; d.v = d.nrow > 1 ? d.row / (d.nrow - 1.0f) : 0.5f;
        }
        for (auto& t : *J["texts"].getArray())
        {
            const juce::String o = t["text"].toString();
            const Spec::Readout* s = nullptr; for (auto& r : p.spec.readouts) if (r.orig == o) s = &r;
            texts.push_back({ pos(t["x"], t["y"]), (float) t["size"], o, s, (bool) t["ink"], t["align"].toString() });
        }
        ready = true;
        startTimerHz(30);
    }
    juce::Point<float> pos(const juce::var& x, const juce::var& y) const
    { return { ((float) x - cx) * K + baseW * 0.5f, (cy - (float) y) * K + baseH * 0.5f }; }
    float scale() const { return getWidth() / baseW; }
    juce::Point<float> at(const juce::MouseEvent& e) const { return e.position / scale(); }   // window -> base coordinates
    void resized() override { if (ready) p.state.state.setProperty("hwscale", scale(), nullptr); }   // remembered per instance
    juce::Rectangle<float> rect(const juce::var& x, const juce::var& y, const juce::var& w, const juce::var& h) const
    { return juce::Rectangle<float>((float) w * K, (float) h * K).withCentre(pos(x, y)); }
    void timerCallback() override
    {
        inS = juce::jmax(p.inPk.exchange(0), inS * 0.86f); outS = juce::jmax(p.outPk.exchange(0), outS * 0.86f);
        repaint();
    }
    juce::RangedAudioParameter* kp(const KnobUI& k) { return k.s ? par(p, k.s->pfn ? k.s->pfn(p) : k.s->param) : nullptr; }

    float angleOf(const KnobUI& k)
    {
        auto* q = kp(k);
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
        g.addTransform(juce::AffineTransform::scale(scale()));
        g.drawImage(img, { 0, 0, baseW, baseH });
        Ctx ctx { p, juce::Time::getMillisecondCounterHiRes() / 1000.0 - t0, db(inS), db(outS), K, [this](float x, float y) { return pos(x, y); }, p.sel.load(), &dots };
        static const juce::StringArray dark { "led", "runled", "tap", "seg", "die" };   // dots on black screens keep a dim "off" body
        for (auto& d : dots)
        {
            const auto c = p.bypassed ? OFF : p.spec.anim ? p.spec.anim(d, ctx) : d.c;
            const auto r = juce::Rectangle<float>(juce::jmax(d.w, 0.6f) * K, juce::jmax(d.h, 0.6f) * K).withCentre(pos(d.x, d.y));
            const bool round = d.n != "led" && d.n != "tap" && d.n != "pxbase" && d.n != "seg" && d.n != "thr" && d.n != "needle";
            if (c.getAlpha() > 0) { if (d.n == "pxbase") { g.setColour(c.withMultipliedAlpha(0.5f)); g.fillRoundedRectangle(r, K * 1.2f); } else glowDot(g, r, c, round); }
            else if (dark.contains(d.n)) { g.setColour(juce::Colour(30, 26, 26)); if (round) g.fillEllipse(r); else g.fillRoundedRectangle(r, r.getWidth() * 0.22f); }
        }
        if (p.spec.extra && ! p.bypassed) p.spec.extra(g, ctx);
        for (int i = 0; i < (int) keys.size(); ++i)
        {
            auto& k = keys[(size_t) i];
            const bool on = k.s && k.s->on && k.s->on(p), off = k.bypass && p.bypassed;
            const bool down = pressed == i || (i == lastPressed && juce::Time::getMillisecondCounterHiRes() < pressUntil);
            const auto r = k.r.expanded((k.round ? 1.0f : 0.35f) * K);   // tight: neighbours in the other layers are pressed too
            auto crop = [&](const juce::Image& src)   // same pixels of another full render of the device
            {
                if (! src.isValid()) return false;
                const float sx = src.getWidth() / baseW;
                g.drawImage(src, r.getX(), r.getY(), r.getWidth(), r.getHeight(), r.getX() * sx, r.getY() * sx, r.getWidth() * sx, r.getHeight() * sx);
                return true;
            };
            auto fill = [&] { if (k.round) g.fillEllipse(k.r.reduced(K * 0.3f)); else g.fillRoundedRectangle(k.r.reduced(K * 0.25f), K * 1.6f); };
            juce::Graphics::ScopedSaveState ss(g);   // overlapping keys (piano sharps over naturals) keep their own pixels
            for (auto& o : keys) if (&o != &k && o.r.intersects(k.r) && o.r.getWidth() < k.r.getWidth() * 0.9f) g.excludeClipRegion(o.r.toNearestInt());
            if (k.r.getHeight() > k.r.getWidth() * 2.5f) g.reduceClipRegion(r.withTrimmedTop(K * 2.2f).toNearestInt());   // long keys: skip the rail over their top
            if (down || off || (on && k.s->dark)) crop(imgDown);        // physically pressed (or latched in)
            else if (on && ! crop(imgLit)) { g.setColour(red.withAlpha(0.62f)); fill(); }
            if (on && k.s->dark) { g.setColour(juce::Colours::black.withAlpha(0.3f)); fill(); }
            if (off) { g.setColour(juce::Colours::black.withAlpha(0.25f)); fill(); }
        }
        for (auto& k : knobs)
        {
            if (k.hidden) { wheel(g, k); continue; }
            const float a = juce::degreesToRadians(angleOf(k));
            g.setColour(k.dark ? juce::Colour(24, 24, 26) : juce::Colour(236, 236, 233));
            g.drawLine({ k.c.translated(std::sin(a) * 1.4f * K, -std::cos(a) * 1.4f * K), k.c.translated(std::sin(a) * 4.3f * K, -std::cos(a) * 4.3f * K) }, 0.6f * K);
        }
        for (auto& t : texts)
        {
            juce::String s = t.s ? t.s->text(p) : t.orig;
            if (focusKnob >= 0 && juce::Time::getMillisecondCounterHiRes() < focusUntil && ! t.ink && &t == firstScreen()) s = knobText(knobs[(size_t) focusKnob]);
            if (t.ink)   // value printed on the body (thumbwheel rate): ink on the panel, live
            {
                g.setFont(sw::mono(t.size * K * 1.3f, true)); g.setColour(juce::Colour(40, 40, 42));
                const float h = t.size * K * 1.6f, w = 60 * K;
                if (t.align == "RIGHT") g.drawText(s, juce::Rectangle<float>(t.c.x - w, t.c.y - h / 2, w, h), juce::Justification::centredRight);
                else g.drawText(s, juce::Rectangle<float>(w, h).withCentre(t.c), juce::Justification::centred);
                continue;
            }
            g.setFont(sw::display(t.size * K * 1.25f));
            const auto r = juce::Rectangle<float>(80 * K, t.size * K * 1.6f).withCentre(t.c);
            for (auto [dx, al] : { std::pair { 1.2f, 0.12f }, { -1.2f, 0.12f }, { 0.0f, 1.0f } })
            { g.setColour(red.withAlpha(al)); g.drawText(s, r.translated(dx, 0), juce::Justification::centred); }
        }
    }
    // thumbwheel: its knurl (cropped from the render) scrolls with the value, so dragging visibly turns it
    void wheel(juce::Graphics& g, const KnobUI& k)
    {
        auto* q = kp(k); if (q == nullptr || ! img.isValid()) return;
        const auto r = juce::Rectangle<float>(5.6f * K, 22 * K).withCentre(k.c);
        const float pitch = 0.84f * K, off = std::fmod(q->getValue() * 60 * K, pitch), sx = img.getWidth() / baseW;
        juce::Graphics::ScopedSaveState ss(g); g.reduceClipRegion(r.reduced(0, 2.5f * K).toNearestInt());
        g.drawImage(img, r.getX(), r.getY() + off - pitch, r.getWidth(), r.getHeight(), r.getX() * sx, r.getY() * sx, r.getWidth() * sx, r.getHeight() * sx);
    }
    const TextUI* firstScreen() const { for (auto& t : texts) if (! t.ink) return &t; return nullptr; }   // shows the knob being turned
    juce::String knobText(const KnobUI& k)
    {
        auto* q = kp(k);
        return q ? q->getCurrentValueAsText().toUpperCase() : juce::String();
    }

    void mouseDown(const juce::MouseEvent& e) override
    {
        for (int i = 0; i < (int) keys.size(); ++i)
            if (keys[(size_t) i].r.contains(at(e)))
            {
                pressed = lastPressed = i; pressUntil = juce::Time::getMillisecondCounterHiRes() + 140;   // a click always shows the travel
                if (keys[(size_t) i].bypass) p.setBypass(! p.bypassed);
                else if (auto* s = keys[(size_t) i].s; s && s->press) s->press(p);
                return;
            }
        for (int j = 0; j < (int) knobs.size(); ++j)
            if (knobs[(size_t) j].s && at(e).getDistanceFrom(knobs[(size_t) j].c) < 7 * K)
                if (auto* q = kp(knobs[(size_t) j]))
                { drag = j; dragV = q->getValue(); dragY = at(e).y; q->beginChangeGesture(); focusKnob = j; focusUntil = juce::Time::getMillisecondCounterHiRes() + 1400; return; }
    }
    void mouseDrag(const juce::MouseEvent& e) override
    {
        if (drag < 0) return;
        auto& k = knobs[(size_t) drag]; auto* q = kp(k);
        float v = juce::jlimit(0.0f, 1.0f, dragV + (dragY - at(e).y) / (e.mods.isShiftDown() ? 600.0f : 150.0f));
        if (! k.s->detents.empty()) v = q->convertTo0to1(std::round(q->convertFrom0to1(v)));
        q->setValueNotifyingHost(v);
        focusUntil = juce::Time::getMillisecondCounterHiRes() + 1400;
    }
    void mouseUp(const juce::MouseEvent&) override
    {
        if (drag >= 0) if (auto* q = kp(knobs[(size_t) drag])) q->endChangeGesture();
        drag = pressed = -1;
    }
    void mouseDoubleClick(const juce::MouseEvent& e) override
    {
        for (auto& k : knobs)
            if (k.s && at(e).getDistanceFrom(k.c) < 7 * K)
                if (auto* q = kp(k)) q->setValueNotifyingHost(q->getDefaultValue());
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
        p->pngDown = HWData::NAME##_alu_hw_down_png; p->pngDownSize = HWData::NAME##_alu_hw_down_pngSize; \
        p->pngLit = HWData::NAME##_alu_hw_lit_png; p->pngLitSize = HWData::NAME##_alu_hw_lit_pngSize;     \
        p->spec = __VA_ARGS__;                                                              \
        return p;                                                                           \
    }
