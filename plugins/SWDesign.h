#pragma once
#include <map>
// SoundWave design system: tokens, fonts, painting helpers and LookAndFeel.
// Standalone (juce_gui_basics only) so plugins and the future DAW share one look.
#include <juce_gui_basics/juce_gui_basics.h>
#include "BinaryData.h"   // SWFonts (juce_add_binary_data)

namespace sw
{
// ---- tokens ---------------------------------------------------------------
namespace colour
{
    inline juce::Colour bg       { 0xffefefef };  // window background
    inline juce::Colour dot      { 0xffcfcfcf };  // dot grid
    inline juce::Colour card     { 0xffffffff };
    inline juce::Colour line     { 0xffdadada };  // hairlines, tracks
    inline juce::Colour subtle   { 0xfff4f4f4 };  // hover fills
    inline juce::Colour text     { 0xff111111 };
    inline juce::Colour text2    { 0xff8a8a8a };  // secondary
    inline juce::Colour accent   { 0xffd71921 };  // ONLY for "active" state
    inline bool dark = false;
    // Themes: same layout, different paint. 0 light · 1 dark grey · 2 Unidad 01 (purple + lime)
    // · 3 Unidad 02 (red + orange) · 4 Unidad 00 (white-blue + blue). The app repaints after calling this.
    inline const juce::StringArray themeNames { "Claro", "Oscuro", "EVA 01 (morado / verde)", "EVA 02 (rojo / naranja)", "EVA 00 (blanco / azul)", "Claude (crema / terracota)" };
    inline int theme = 0;
    // SoundWave's red, in a few shades (the light and dark themes use the one you pick; EVA themes keep their own)
    inline const juce::StringArray redNames { juce::String::fromUTF8("Carmín"), "Cereza", "Coral", juce::String::fromUTF8("Bermellón"), "Granate", juce::String::fromUTF8("Rubí") };
    inline const juce::uint32 redValues[] { 0xffd71921, 0xffe0244b, 0xffff4d3d, 0xffef3b1c, 0xff9e1b24, 0xffc2185b };
    inline int red = 0;
    inline void setTheme(int t)
    {
        struct P { juce::uint32 bg, dot, card, line, subtle, text, text2, accent; bool dark; };
        static const P p[] {
            { 0xffd3d4d8, 0xffbfc0c5, 0xffe6e7ea, 0xffc4c5ca, 0xffd9dade, 0xff141518, 0xff767880, 0xffd71921, false },   // light: soft greys, no pure white (same family as the dark one)   // light: soft greys, no pure white (same family as the dark one)
            { 0xff2b2c30, 0xff3b3c41, 0xff36373c, 0xff4a4b51, 0xff404147, 0xfff0f0f2, 0xffa3a3ab, 0xffe8343b, true },
            { 0xff261a36, 0xff3a2a52, 0xff33244a, 0xff523d77, 0xff40305e, 0xffeaffdc, 0xffa3d98a, 0xff8ef542, true },
            { 0xff2a1414, 0xff4a2020, 0xff3b1b1b, 0xff612a2a, 0xff4b2222, 0xfffff0e3, 0xfff0a46e, 0xffff8a1f, true },
            { 0xffe7ecf4, 0xffc5d0e2, 0xffffffff, 0xffcbd5e6, 0xffeef2f9, 0xff17284a, 0xff6b7fa5, 0xff2a63d9, false },
            { 0xffe8e3d8, 0xffd3ccbe, 0xfff3efe7, 0xffd8d0c2, 0xffece6db, 0xff1f1d1a, 0xff8b8476, 0xffd97757, false } };   // Claude: warm cream paper, ink, terracotta
        theme = juce::jlimit(0, 5, t);
        const auto& c = p[theme];
        bg = juce::Colour(c.bg); dot = juce::Colour(c.dot); card = juce::Colour(c.card); line = juce::Colour(c.line);
        subtle = juce::Colour(c.subtle); text = juce::Colour(c.text); text2 = juce::Colour(c.text2); accent = juce::Colour(c.accent); dark = c.dark;
        if (theme <= 1) accent = juce::Colour(redValues[juce::jlimit(0, 5, red)]).brighter(theme == 1 ? 0.12f : 0.0f);   // a touch brighter on dark
    }
    inline void setDark(bool d) { setTheme(d ? 1 : 0); }
}
namespace space  { constexpr int xs = 4, s = 8, m = 12, l = 16, xl = 24, grid = 16; }
namespace radius { constexpr float card = 18.0f, control = 10.0f, pill = 1000.0f; }
namespace stroke { constexpr float hair = 1.0f, track = 2.0f, value = 2.5f; }

// ---- fonts ----------------------------------------------------------------
inline juce::Typeface::Ptr dotoFace()
{
    static auto t = juce::Typeface::createSystemTypefaceFor(BinaryData::Doto_ttf, BinaryData::Doto_ttfSize);
    return t;
}
inline juce::Typeface::Ptr monoFace(bool bold = false)
{
    static auto r = juce::Typeface::createSystemTypefaceFor(BinaryData::SpaceMonoRegular_ttf, BinaryData::SpaceMonoRegular_ttfSize);
    static auto b = juce::Typeface::createSystemTypefaceFor(BinaryData::SpaceMonoBold_ttf, BinaryData::SpaceMonoBold_ttfSize);
    return bold ? b : r;
}
// Display / numeric readouts (dot matrix)
inline juce::Font display(float h, float tracking = 0.04f)
{
    return juce::Font(juce::FontOptions(dotoFace()).withHeight(h).withKerningFactor(tracking));
}
// Body / labels (mono). Labels are usually uppercase + letterspaced.
inline juce::Font mono(float h, bool bold = false, float tracking = 0.0f)
{
    return juce::Font(juce::FontOptions(monoFace(bold)).withHeight(h).withKerningFactor(tracking));
}
inline juce::Font label(float h = 10.0f) { return mono(h, false, 0.12f); }

// Numbers in the display font. Doto's '.' reads like '+', so the point is drawn as a square dot.
inline float numberWidth(const juce::String& s, const juce::Font& f)
{
    auto runs = juce::StringArray::fromTokens(s, ".", "");
    float w = (runs.size() - 1) * f.getHeight() * 0.3f;
    for (auto& r : runs) w += juce::GlyphArrangement::getStringWidth(f, r);
    return w;
}
// Draws s with its left edge at x and the digits vertically centred on centreY.
// Soft glow for accent strokes: a few wider, faint passes under the line (no blur, cheap)

// ---- smooth transitions: a value per component + key eases toward its target (about 150 ms) and the component
// repaints until it arrives. Paint code asks "how far along is this hover / press / switch" instead of jumping.
struct Anim : juce::Timer
{
    struct Entry { juce::Component::SafePointer<juce::Component> c; float v, target; };
    std::map<std::pair<juce::Component*, juce::String>, Entry> entries;
    static Anim& get() { static auto* a = new Anim(); return *a; }   // ponytail: leaked on purpose, lives as long as the app
    float value(juce::Component& c, const juce::String& key, float target)
    {
        auto& e = entries[{ &c, key }];
        if (e.c == nullptr) { e = { &c, target, target }; return target; }   // first sight (or a new component here): no jump-in
        e.target = target;
        if (std::abs(e.v - target) > 0.001f && !isTimerRunning()) startTimerHz(60);
        return e.v;
    }
    void timerCallback() override
    {
        bool moving = false;
        for (auto it = entries.begin(); it != entries.end();)
        {
            auto& e = it->second;
            if (e.c == nullptr) { it = entries.erase(it); continue; }
            if (e.v != e.target)
            {
                e.v += (e.target - e.v) * 0.28f;
                if (std::abs(e.v - e.target) < 0.004f) e.v = e.target;
                e.c->repaint(); moving = true;
            }
            ++it;
        }
        if (!moving) stopTimer();
    }
};
inline float anim(juce::Component& c, const juce::String& key, float target) { return Anim::get().value(c, key, target); }
inline float anim(juce::Component& c, const juce::String& key, bool on) { return anim(c, key, on ? 1.0f : 0.0f); }

inline void drawNumber(juce::Graphics& g, const juce::String& s, const juce::Font& f, float x, float centreY)
{
    g.setFont(f);
    auto h = f.getHeight(), base = centreY + f.getAscent() * 0.36f, dot = h * 0.11f;
    auto runs = juce::StringArray::fromTokens(s, ".", "");
    for (int i = 0; i < runs.size(); ++i)
    {
        if (i > 0) { g.fillRect(x + h * 0.15f - dot * 0.5f, base - dot, dot, dot); x += h * 0.3f; }
        g.drawSingleLineText(runs[i], juce::roundToInt(x), juce::roundToInt(base));
        x += juce::GlyphArrangement::getStringWidth(f, runs[i]);
    }
}

// ---- painting helpers -----------------------------------------------------
inline void paintDotGrid(juce::Graphics& g, juce::Rectangle<int> area, int step = space::grid)
{
    g.setColour(colour::bg);
    g.fillRect(area);
    g.setColour(colour::dot);
    for (int y = area.getY() + step / 2; y < area.getBottom(); y += step)
        for (int x = area.getX() + step / 2; x < area.getRight(); x += step)
            g.fillEllipse((float) x - 0.9f, (float) y - 0.9f, 1.8f, 1.8f);
}
inline void paintCard(juce::Graphics& g, juce::Rectangle<float> r, float rad = radius::card)
{
    g.setColour(colour::card);
    g.fillRoundedRectangle(r, rad);
    g.setColour(colour::line);
    g.drawRoundedRectangle(r.reduced(0.5f), rad, stroke::hair);
}
// Small uppercase caption, e.g. card titles.
inline void paintCaption(juce::Graphics& g, const juce::String& s, juce::Rectangle<int> r,
                         juce::Justification j = juce::Justification::centredLeft, juce::Colour c = colour::text2)
{
    g.setColour(c);
    g.setFont(label());
    g.drawText(s.toUpperCase(), r, j, true);
}

// ---- LookAndFeel ----------------------------------------------------------
struct LookAndFeel : juce::LookAndFeel_V4
{
    LookAndFeel() : juce::LookAndFeel_V4(juce::LookAndFeel_V4::getLightColourScheme()) { applyColours(); }
    void applyColours()   // also called after switching night mode
    {
        using namespace colour;
        auto s = getCurrentColourScheme();
        s.setUIColour(ColourScheme::windowBackground, bg);
        s.setUIColour(ColourScheme::widgetBackground, card);
        s.setUIColour(ColourScheme::menuBackground,   card);
        s.setUIColour(ColourScheme::outline,          line);
        s.setUIColour(ColourScheme::defaultText,      text);
        s.setUIColour(ColourScheme::defaultFill,      text);
        s.setUIColour(ColourScheme::highlightedText,  card);
        s.setUIColour(ColourScheme::highlightedFill,  text);
        s.setUIColour(ColourScheme::menuText,         text);
        setColourScheme(s);

        setColour(juce::ResizableWindow::backgroundColourId, bg);
        setColour(juce::Label::textColourId, text);
        setColour(juce::TextButton::buttonColourId, card);
        setColour(juce::TextButton::buttonOnColourId, text);
        setColour(juce::TextButton::textColourOffId, text);
        setColour(juce::TextButton::textColourOnId, card);
        setColour(juce::ComboBox::backgroundColourId, card);
        setColour(juce::ComboBox::outlineColourId, line);
        setColour(juce::ComboBox::textColourId, text);
        setColour(juce::ComboBox::arrowColourId, text);
        setColour(juce::PopupMenu::backgroundColourId, card.withAlpha(0.995f));   // not opaque, so the corners can be round
        setColour(juce::PopupMenu::textColourId, text);
        setColour(juce::PopupMenu::highlightedBackgroundColourId, subtle);
        setColour(juce::PopupMenu::highlightedTextColourId, text);
        setColour(juce::TextEditor::backgroundColourId, card);
        setColour(juce::TextEditor::outlineColourId, line);
        setColour(juce::TextEditor::focusedOutlineColourId, text);
        setColour(juce::TextEditor::textColourId, text);
        setColour(juce::TextEditor::highlightColourId, line);
        setColour(juce::CaretComponent::caretColourId, accent);
        setColour(juce::Slider::textBoxTextColourId, text);
        setColour(juce::Slider::textBoxOutlineColourId, juce::Colours::transparentBlack);
        setColour(juce::ScrollBar::thumbColourId, text2);
        setColour(juce::TooltipWindow::backgroundColourId, text.withAlpha(0.995f));   // not opaque: round corners
        setColour(juce::TooltipWindow::textColourId, card);
        setColour(juce::TabbedComponent::backgroundColourId, juce::Colours::transparentBlack);
        setColour(juce::TabbedComponent::outlineColourId, juce::Colours::transparentBlack);
        setColour(juce::TabbedButtonBar::tabOutlineColourId, juce::Colours::transparentBlack);
        setColour(juce::TabbedButtonBar::frontOutlineColourId, juce::Colours::transparentBlack);
        setColour(juce::ListBox::backgroundColourId, card);
    }

    // Every default-font text in JUCE becomes Space Mono.
    juce::Typeface::Ptr getTypefaceForFont(const juce::Font& f) override
    {
        if (f.getTypefaceName() == juce::Font::getDefaultSansSerifFontName()
            || f.getTypefaceName() == juce::Font::getDefaultMonospacedFontName())
            return monoFace(f.isBold());
        return juce::LookAndFeel_V4::getTypefaceForFont(f);
    }

    // Active = being dragged or hovered.
    static bool isActive(juce::Component& c) { return c.isMouseButtonDown() || c.isMouseOverOrDragging(); }

    // --- rotary knob: thin track, value arc, dot indicator
    void drawRotarySlider(juce::Graphics& g, int x, int y, int w, int h, float pos,
                          float a0, float a1, juce::Slider& s) override
    {
        auto b = juce::Rectangle<int>(x, y, w, h).toFloat();
        auto size = juce::jmin(b.getWidth(), b.getHeight());
        auto c = b.getCentre();
        auto r = size * 0.5f - 3.0f;
        auto ang = a0 + pos * (a1 - a0);
        auto hotT = anim(s, "hot", s.isMouseButtonDown() || s.isMouseOverOrDragging());
        auto ink = colour::text.interpolatedWith(colour::accent, hotT);

        juce::Path track;
        track.addCentredArc(c.x, c.y, r, r, 0, a0, a1, true);
        g.setColour(colour::line);
        g.strokePath(track, juce::PathStrokeType(stroke::track, juce::PathStrokeType::curved, juce::PathStrokeType::rounded));

        // bipolar ranges (e.g. -18..+18 dB) draw from zero
        auto from = a0;
        if (s.getMinimum() < 0.0 && s.getMaximum() > 0.0)
            from = a0 + (float) s.valueToProportionOfLength(0.0) * (a1 - a0);
        if (std::abs(ang - from) > 0.001f)
        {
            juce::Path arc;
            arc.addCentredArc(c.x, c.y, r, r, 0, juce::jmin(from, ang), juce::jmax(from, ang), true);
            g.setColour(ink); g.strokePath(arc, juce::PathStrokeType(stroke::value, juce::PathStrokeType::curved, juce::PathStrokeType::rounded));
        }

        // face: white disc with hairline, dot indicator
        auto fr = r * 0.70f;
        g.setColour(colour::card.interpolatedWith(colour::subtle, hotT));
        g.fillEllipse(c.x - fr, c.y - fr, fr * 2, fr * 2);
        g.setColour(colour::line);
        g.drawEllipse(c.x - fr, c.y - fr, fr * 2, fr * 2, stroke::hair);
        auto dp = c.getPointOnCircumference(fr * 0.66f, ang);
        auto dr = juce::jmax(2.0f, size * 0.035f);
        g.setColour(ink);
        g.fillEllipse(dp.x - dr, dp.y - dr, dr * 2, dr * 2);
    }

    // --- linear slider / fader: hairline track, black fill, pill cap
    void drawLinearSlider(juce::Graphics& g, int x, int y, int w, int h, float pos, float minPos, float maxPos,
                          juce::Slider::SliderStyle style, juce::Slider& s) override
    {
        if (style != juce::Slider::LinearHorizontal && style != juce::Slider::LinearVertical
            && style != juce::Slider::LinearBar && style != juce::Slider::LinearBarVertical)
            return juce::LookAndFeel_V4::drawLinearSlider(g, x, y, w, h, pos, minPos, maxPos, style, s);

        auto b = juce::Rectangle<int>(x, y, w, h).toFloat();
        auto vert = s.isVertical();
        auto hotT = anim(s, "hot", isActive(s));
        auto hotInk = colour::text2.interpolatedWith(colour::accent, hotT);
        if (style == juce::Slider::LinearBar || style == juce::Slider::LinearBarVertical)
        {
            g.setColour(colour::subtle); g.fillRoundedRectangle(b, radius::control * 0.6f);
            auto f = vert ? b.withTop(pos) : b.withRight(pos);
            g.setColour(hotInk); g.fillRoundedRectangle(f, radius::control * 0.6f);
            return;
        }
        auto c = b.getCentre();
        auto start = vert ? juce::Point<float>(c.x, b.getBottom()) : juce::Point<float>(b.getX(), c.y);
        auto thumb = vert ? juce::Point<float>(c.x, pos) : juce::Point<float>(pos, c.y);
        g.setColour(colour::line);
        g.drawLine(juce::Line<float>(start, vert ? juce::Point<float>(c.x, b.getY()) : juce::Point<float>(b.getRight(), c.y)), stroke::track);
        g.setColour(hotInk);
        g.drawLine(juce::Line<float>(start, thumb), 1.5f);
        // fader cap: a slim key
        auto cap = vert ? juce::Rectangle<float>(0, 0, juce::jmin(24.0f, b.getWidth()), 9.0f)
                        : juce::Rectangle<float>(0, 0, 9.0f, juce::jmin(24.0f, b.getHeight()));
        cap = cap.withCentre(thumb);
        g.setColour(colour::card); g.fillRoundedRectangle(cap, 3.0f);
        g.setColour(colour::text.interpolatedWith(colour::accent, hotT)); g.drawRoundedRectangle(cap.reduced(0.75f), 3.0f, 1.2f);
        g.drawLine(vert ? juce::Line<float>(cap.getX() + 6, thumb.y, cap.getRight() - 6, thumb.y)
                        : juce::Line<float>(thumb.x, cap.getY() + 6, thumb.x, cap.getBottom() - 6), 1.0f);
    }
    int getSliderThumbRadius(juce::Slider& s) override { return s.isRotary() ? 0 : 7; }

    // --- buttons: pills; toggled-on = black, toggled-on + accent flag = red
    void drawButtonBackground(juce::Graphics& g, juce::Button& b, const juce::Colour&, bool over, bool down) override
    {
        auto r = b.getLocalBounds().toFloat().reduced(0.5f);
        auto rad = juce::jmin(4.0f, r.getHeight() * 0.5f);   // compact keys with a small radius (like a pro DAW), not pills
        auto onT = anim(b, "on", b.getToggleState()), overT = anim(b, "over", over), downT = anim(b, "down", down);
        auto lit = b.getProperties()["swAccent"] ? colour::accent : colour::text;
        auto rest = colour::card.interpolatedWith(colour::subtle, overT).interpolatedWith(colour::line, downT);
        g.setColour(rest.interpolatedWith(lit, onT)); g.fillRoundedRectangle(r, rad);
        g.setColour(colour::line.withMultipliedAlpha(1.0f - onT)); g.drawRoundedRectangle(r, rad, stroke::hair);
    }
    juce::Font getTextButtonFont(juce::TextButton&, int h) override { return label(juce::jlimit(9.0f, 13.0f, h * 0.4f)); }
    void drawButtonText(juce::Graphics& g, juce::TextButton& b, bool, bool) override
    {
        g.setFont(getTextButtonFont(b, b.getHeight()));
        g.setColour(colour::text.interpolatedWith(colour::card, anim(b, "on", b.getToggleState())).withMultipliedAlpha(b.isEnabled() ? 1.0f : 0.4f));
        g.drawText(b.getButtonText().toUpperCase(), b.getLocalBounds().reduced(6, 0), juce::Justification::centred, true);
    }

    // --- toggle: small switch (red when on) + label
    void drawToggleButton(juce::Graphics& g, juce::ToggleButton& b, bool over, bool) override
    {
        auto r = b.getLocalBounds().toFloat();
        auto sw = juce::Rectangle<float>(r.getX() + 2, r.getCentreY() - 8, 30, 16);
        auto onT = anim(b, "on", b.getToggleState()), overT = anim(b, "over", over);
        g.setColour(colour::card.interpolatedWith(colour::subtle, overT).interpolatedWith(colour::accent, onT)); g.fillRoundedRectangle(sw, 8);   // flat, no glow
        g.setColour(colour::line.withMultipliedAlpha(1.0f - onT)); g.drawRoundedRectangle(sw.reduced(0.5f), 8, stroke::hair);
        auto k = juce::Rectangle<float>(12, 12).withCentre({ sw.getX() + 8 + (sw.getWidth() - 16) * onT, sw.getCentreY() });
        g.setColour(colour::text.interpolatedWith(colour::card, onT)); g.fillEllipse(k);
        g.setColour(colour::text.withMultipliedAlpha(b.isEnabled() ? 1.0f : 0.4f));
        g.setFont(label(11.0f));
        g.drawText(b.getButtonText().toUpperCase(), r.withLeft(sw.getRight() + 8), juce::Justification::centredLeft, true);
    }

    // --- combo box / popup menus
    void drawComboBox(juce::Graphics& g, int w, int h, bool down, int, int, int, int, juce::ComboBox& cb) override
    {
        auto r = juce::Rectangle<float>(0, 0, (float) w, (float) h).reduced(0.5f);
        auto openT = anim(cb, "open", down || cb.isPopupActive()), overT = anim(cb, "over", cb.isMouseOver(true));
        g.setColour(colour::card.interpolatedWith(colour::subtle, juce::jmax(openT, overT * 0.6f)));
        g.fillRoundedRectangle(r, 4.0f);
        g.setColour(colour::line.interpolatedWith(colour::text, juce::jmax(openT, cb.hasKeyboardFocus(true) ? 1.0f : 0.0f)));
        g.drawRoundedRectangle(r, 4.0f, stroke::hair);
        juce::Path p;  // chevron
        auto cx = (float) w - h * 0.55f, cy = h * 0.5f;
        p.startNewSubPath(cx - 4, cy - 2); p.lineTo(cx, cy + 2); p.lineTo(cx + 4, cy - 2);
        g.setColour(colour::text); g.strokePath(p, juce::PathStrokeType(1.5f));
    }
    juce::Font getComboBoxFont(juce::ComboBox& cb) override { return mono(juce::jlimit(10.0f, 14.0f, cb.getHeight() * 0.45f)); }
    void positionComboBoxText(juce::ComboBox& cb, juce::Label& l) override
    {
        l.setBounds(cb.getHeight() / 2, 0, cb.getWidth() - cb.getHeight() * 3 / 2, cb.getHeight());
        l.setFont(getComboBoxFont(cb));
    }
    void drawPopupMenuBackground(juce::Graphics& g, int w, int h) override
    {
        auto r = juce::Rectangle<float>(0, 0, (float) w, (float) h).reduced(0.5f);
        g.setColour(colour::card); g.fillRoundedRectangle(r, 12.0f);
        g.setColour(colour::line); g.drawRoundedRectangle(r, 12.0f, 1.0f);
    }
    int getPopupMenuBorderSize() override { return 6; }
    // no native drop shadow: on Windows it's a square box that pokes out behind the round corners
    int getMenuWindowFlags() override { return 0; }
    // drop-down lists open just below their box, never on top of it (the box would peek out behind the round corners)
    juce::PopupMenu::Options getOptionsForComboBoxPopupMenu(juce::ComboBox& box, juce::Label& l) override
    {
        auto o = juce::LookAndFeel_V4::getOptionsForComboBoxPopupMenu(box, l);
        auto b = box.getScreenBounds();
        return o.withTargetScreenArea(b.withY(b.getBottom() + 4).withHeight(1));
    }
    // scroll arrows of long menus: just a chevron (the default fills a square box over the round corners)
    void drawPopupMenuUpDownArrow(juce::Graphics& g, int w, int h, bool up) override
    {
        const float cx = w * 0.5f, cy = h * 0.5f;
        juce::Path p; p.startNewSubPath(cx - 4, cy + (up ? 2 : -2)); p.lineTo(cx, cy + (up ? -2 : 2)); p.lineTo(cx + 4, cy + (up ? 2 : -2));
        g.setColour(colour::text2); g.strokePath(p, juce::PathStrokeType(1.5f));
    }
    juce::Font getPopupMenuFont() override { return mono(13.0f); }
    void drawPopupMenuItem(juce::Graphics& g, const juce::Rectangle<int>& area, bool sep, bool active, bool hi, bool ticked,
                           bool sub, const juce::String& text, const juce::String& shortcut, const juce::Drawable*, const juce::Colour*) override
    {
        if (sep) { g.setColour(colour::line); g.fillRect(area.reduced(8, 0).withHeight(1).withY(area.getCentreY())); return; }
        auto r = area.reduced(4, 1);
        if (hi && active) { g.setColour(colour::subtle); g.fillRoundedRectangle(r.toFloat(), 6.0f); }
        if (ticked) { g.setColour(colour::accent); g.fillEllipse(juce::Rectangle<float>(6, 6).withCentre({ r.getX() + 10.0f, (float) r.getCentreY() })); }
        g.setColour(colour::text.withMultipliedAlpha(active ? 1.0f : 0.4f));
        g.setFont(getPopupMenuFont());
        auto tr = r.withTrimmedLeft(20).withTrimmedRight(12);
        g.drawText(text, tr, juce::Justification::centredLeft, true);
        if (shortcut.isNotEmpty()) { g.setColour(colour::text2); g.drawText(shortcut, tr, juce::Justification::centredRight, true); }
        if (sub) g.drawText(">", tr, juce::Justification::centredRight, false);
    }

    // --- scrollbars: thin pill thumb, no track
    int getDefaultScrollbarWidth() override { return 8; }
    void drawScrollbar(juce::Graphics& g, juce::ScrollBar&, int x, int y, int w, int h, bool vert,
                       int start, int size, bool over, bool down) override
    {
        auto t = vert ? juce::Rectangle<int>(x, start, w, size) : juce::Rectangle<int>(start, y, size, h);
        g.setColour((down ? colour::text : over ? colour::text2 : colour::line));
        g.fillRoundedRectangle(t.toFloat().reduced(2.0f), (vert ? w : h) * 0.5f);
    }

    // --- tabs: segmented pills (front = black)
    int getTabButtonOverlap(int) override { return 0; }
    int getTabButtonBestWidth(juce::TabBarButton& b, int depth) override
    {
        return juce::GlyphArrangement::getStringWidthInt(label(11.0f), b.getButtonText().toUpperCase()) + depth;
    }
    void drawTabButton(juce::TabBarButton& b, juce::Graphics& g, bool over, bool) override
    {
        auto r = b.getActiveArea().toFloat().reduced(2.0f, 3.0f);
        auto front = b.isFrontTab();
        g.setColour(front ? colour::text : over ? colour::subtle : juce::Colours::transparentBlack);
        g.fillRoundedRectangle(r, r.getHeight() * 0.5f);
        g.setColour(front ? colour::card : colour::text);
        g.setFont(label(11.0f));
        g.drawText(b.getButtonText().toUpperCase(), r, juce::Justification::centred, true);
    }
    void drawTabbedButtonBarBackground(juce::TabbedButtonBar&, juce::Graphics&) override {}
    void drawTabAreaBehindFrontButton(juce::TabbedButtonBar&, juce::Graphics&, int, int) override {}

    void drawCornerResizer(juce::Graphics& g, int w, int h, bool over, bool down) override
    {
        g.setColour(down || over ? colour::text : colour::text2);
        for (int i = 0; i < 3; ++i)
            for (int j = 0; j <= i; ++j)
                g.fillEllipse(w - 4.0f - j * 4.0f - 1, h - 4.0f - (i - j) * 4.0f - 1, 2, 2);
    }

    // --- tooltips / labels / text editors
    void drawTooltip(juce::Graphics& g, const juce::String& t, int w, int h) override
    {
        g.setColour(colour::text); g.fillRoundedRectangle(0, 0, (float) w, (float) h, 6.0f);
        g.setColour(colour::card); g.setFont(mono(12.0f));
        g.drawText(t, 0, 0, w, h, juce::Justification::centred, true);
    }
    juce::Font getLabelFont(juce::Label& l) override { return mono(juce::jmin(14.0f, l.getFont().getHeight())); }
    void drawTextEditorOutline(juce::Graphics& g, int w, int h, juce::TextEditor& e) override
    {
        g.setColour(e.hasKeyboardFocus(true) ? colour::text : colour::line);
        g.drawRoundedRectangle(0.5f, 0.5f, w - 1.0f, h - 1.0f, radius::control, stroke::hair);
    }
    void fillTextEditorBackground(juce::Graphics& g, int w, int h, juce::TextEditor&) override
    {
        g.setColour(colour::card); g.fillRoundedRectangle(0, 0, (float) w, (float) h, radius::control);
    }
};
} // namespace sw
