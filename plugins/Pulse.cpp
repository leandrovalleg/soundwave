// Pulse — drum machine: 8 synthesized drums (no samples), one per MIDI note from C1 (36) up:
// C1 kick · C#1 snare · D1 clap · D#1 closed hat · E1 open hat · F1 tom · F#1 rim · G1 perc. Notes above repeat the pattern.
#include "Common.h"

namespace pulse {

inline const juce::StringArray pads { "kick", "snare", "clap", "chat", "ohat", "tom", "rim", "perc" };
inline const juce::StringArray names { "Kick", "Snare", "Clap", "Closed Hat", "Open Hat", "Tom", "Rim", "Perc" };

struct Drum
{
    int kind = 0; double sr = 44100;
    float t = 1e9f, vel = 0, ph = 0, ph2 = 0, noiseHp = 0, bp1 = 0, bp2 = 0;
    juce::Random rng;
    void trigger(float v) { t = 0; vel = v; ph = ph2 = 0; }
    void choke() { t = 1e9f; }

    // one sample; tune scales pitch, decay in seconds, tone brightens noise
    float next(float tune, float decay, float tone)
    {
        if (t > decay * 6 + 0.5f) return 0;
        const float dt = 1.0f / (float) sr, env = std::exp(-t / juce::jmax(0.005f, decay));
        auto noise = [&] { return rng.nextFloat() * 2 - 1; };
        auto hp = [&](float x, float hz) { noiseHp += (1 - std::exp(-2 * juce::MathConstants<float>::pi * hz / (float) sr)) * (x - noiseHp); return x - noiseHp; };   // one-pole high-pass
        auto bandpass = [&](float x, float hz, float q)   // simple 2-pole resonator
        {
            const float w = 2 * juce::MathConstants<float>::pi * hz / (float) sr, r = 1 - w / (2 * q);
            const float y = x * (1 - r) + 2 * r * std::cos(w) * bp1 - r * r * bp2; bp2 = bp1; bp1 = y; return y;
        };
        float out = 0;
        switch (kind)
        {
            case 0: { // kick: sine with a fast pitch drop + click
                const float f = 48 * tune + 110 * tune * std::exp(-t * 28);
                ph += f * dt; out = std::sin(ph * juce::MathConstants<float>::twoPi) * env + noise() * std::exp(-t * 400) * 0.15f; break; }
            case 1: { // snare: tone + bright noise
                ph += 185 * tune * dt; ph2 += 330 * tune * dt;
                const float body = (std::sin(ph * 6.2832f) + 0.5f * std::sin(ph2 * 6.2832f)) * std::exp(-t / 0.06f);
                out = body * 0.6f + hp(noise(), 1200 + tone * 4000) * env; break; }
            case 2: { // clap: three quick bursts then a tail, band-passed
                const float burst = (std::fmod(t, 0.011f) < 0.004f && t < 0.033f) ? 1.0f : (t >= 0.033f ? env : 0.0f);
                out = bandpass(noise(), (1100 + tone * 1200) * tune, 2.5f) * burst * 3; break; }
            case 3: case 4: { // hats: metallic squares + high noise
                float m = 0; const float base = 320 * tune;
                for (float k : { 2.0f, 3.0f, 4.16f, 5.43f, 6.79f, 8.21f }) m += std::sin(std::fmod(t * base * k, 1.0f) * 6.2832f) > 0 ? 1.0f : -1.0f;
                out = hp(m * 0.15f + noise() * 0.5f, 6000 + tone * 3000) * env; break; }
            case 5: { // tom
                const float f = 90 * tune + 60 * tune * std::exp(-t * 18);
                ph += f * dt; out = std::sin(ph * 6.2832f) * env; break; }
            case 6: { // rim: short resonant click
                out = bandpass(noise() * std::exp(-t * 900) + (t < dt * 2 ? 1.0f : 0.0f), 1700 * tune, 12) * env * 2; break; }
            default: { // perc: two detuned squares through a resonator (cowbell-ish)
                ph += 540 * tune * dt; ph2 += 800 * tune * dt;
                const float sq = (std::fmod(ph, 1.0f) < 0.5f ? 1.0f : -1.0f) + (std::fmod(ph2, 1.0f) < 0.5f ? 1.0f : -1.0f);
                out = bandpass(sq, (700 + tone * 900) * tune, 3) * env; break; }
        }
        t += dt;
        return out * vel;
    }
};

} // namespace pulse

struct Pulse : SWEffect
{
    static Layout layout()
    {
        Layout l;
        const float decays[] { 0.35f, 0.18f, 0.2f, 0.05f, 0.35f, 0.3f, 0.04f, 0.15f };
        for (int i = 0; i < 8; ++i)
        {
            auto id = pulse::pads[i], nm = pulse::names[i];
            l.add(param(id + "_tune", nm + " Tune", 0.5f, 2, 1, "x"));
            l.add(param(id + "_dec", nm + " Decay", 0.01f, 2, decays[i], "s", 0.3f));
            l.add(param(id + "_tone", nm + " Tone", 0, 1, 0.5f));
            l.add(param(id + "_lvl", nm + " Level", -36, 6, i == 0 ? 0.0f : -4.0f, "dB"));
        }
        l.add(param("gain", "Volume", -36, 6, -3, "dB"));
        return l;
    }
    Pulse() : SWEffect(layout(), true) { for (int i = 0; i < 8; ++i) drums[i].kind = i; }

    bool acceptsMidi() const override { return true; }
    double getTailLengthSeconds() const override { return 2.0; }
    void prepareToPlay(double sr, int) override { for (auto& d : drums) d.sr = sr; }

    void processBlock(juce::AudioBuffer<float>& buf, juce::MidiBuffer& midi) override
    {
        juce::ScopedNoDenormals nd;
        buf.clear();
        float tune[8], dec[8], tone[8], lvl[8];
        for (int i = 0; i < 8; ++i)
        {
            auto id = pulse::pads[i];
            tune[i] = state.getRawParameterValue(id + "_tune")->load(); dec[i] = state.getRawParameterValue(id + "_dec")->load();
            tone[i] = state.getRawParameterValue(id + "_tone")->load();
            lvl[i] = juce::Decibels::decibelsToGain(state.getRawParameterValue(id + "_lvl")->load());
        }
        auto it = midi.begin();
        const int n = buf.getNumSamples();
        for (int s = 0; s < n; ++s)
        {
            for (; it != midi.end() && (*it).samplePosition <= s; ++it)
            {
                auto m = (*it).getMessage();
                if (! m.isNoteOn()) continue;
                const int pad = ((m.getNoteNumber() - 36) % 12 + 12) % 12;
                if (pad >= 8) continue;
                if (pad == 3) drums[4].choke();   // closed hat cuts the open one
                drums[pad].trigger(m.getFloatVelocity());
            }
            float x = 0;
            for (int i = 0; i < 8; ++i) x += drums[i].next(tune[i], dec[i], tone[i]) * lvl[i];
            x = std::tanh(x);
            for (int c = 0; c < buf.getNumChannels(); ++c) buf.setSample(c, s, x);
        }
        buf.applyGain(juce::Decibels::decibelsToGain(get("gain")));
    }

    pulse::Drum drums[8];
};
SW_ENTRY(Pulse)
