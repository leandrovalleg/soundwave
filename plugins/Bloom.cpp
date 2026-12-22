// Bloom — 2-operator FM synth: electric pianos, bells, glassy pads and plucky basses.
// A sine modulator (with feedback) bends a sine carrier; the FM amount has its own decay, so notes start bright and mellow out.
#include "Common.h"

namespace bloom {

inline const juce::StringArray ratios { "0.5", "1", "2", "3", "4", "5", "7", "9", "14" };
inline float ratioValue(int i) { static const float r[] { 0.5f, 1, 2, 3, 4, 5, 7, 9, 14 }; return r[juce::jlimit(0, 8, i)]; }

struct Params
{
    float ratio, index, idxSustain, idxDecay, feedback, fine, tone, velIndex;
    juce::ADSR::Parameters amp;
};

struct Voice : juce::SynthesiserVoice
{
    Params* p = nullptr;
    juce::ADSR ampEnv;
    double pc = 0, pm = 0;
    float note = 60, vel = 0, idxEnv = 1, lastMod = 0, lp[2] {};
    bool canPlaySound(juce::SynthesiserSound*) override { return true; }
    void startNote(int n, float v, juce::SynthesiserSound*, int) override
    {
        note = (float) n; vel = v; pc = pm = 0; idxEnv = 1; lastMod = 0; lp[0] = lp[1] = 0;
        ampEnv.setSampleRate(getSampleRate()); ampEnv.setParameters(p->amp); ampEnv.noteOn();
    }
    void stopNote(float, bool tail) override
    {
        if (tail) ampEnv.noteOff();
        else { clearCurrentNote(); ampEnv.reset(); }
    }
    void pitchWheelMoved(int) override {}
    void controllerMoved(int, int) override {}

    void renderNextBlock(juce::AudioBuffer<float>& out, int start, int num) override
    {
        if (!isVoiceActive()) return;
        const double sr = getSampleRate(), twoPi = juce::MathConstants<double>::twoPi;
        const double hz = 440.0 * std::pow(2.0, (note - 69.0) / 12.0);
        const double carInc = hz / sr, modInc = hz * p->ratio * std::pow(2.0, p->fine / 1200.0) / sr;
        const float decay = (float) std::exp(-1.0 / (juce::jmax(0.005f, p->idxDecay) * sr));
        // brighter when played harder; the tone knob is a gentle low-pass that follows the note
        const float index = p->index * (1.0f - p->velIndex + p->velIndex * vel);
        const float cut = juce::jlimit(40.0f, (float) sr * 0.45f, (float) hz * (1.0f + p->tone * 60.0f));
        const float k = 1.0f - std::exp(-juce::MathConstants<float>::twoPi * cut / (float) sr);
        for (int i = 0; i < num; ++i)
        {
            idxEnv *= decay;
            const float amt = index * (p->idxSustain + (1.0f - p->idxSustain) * idxEnv);
            const float mod = (float) std::sin(twoPi * pm + p->feedback * 2.0f * lastMod);
            lastMod = mod;
            float s = (float) std::sin(twoPi * pc + amt * mod);
            pc += carInc; if (pc >= 1) pc -= 1;
            pm += modInc; if (pm >= 1) pm -= 1;
            lp[0] += k * (s - lp[0]); s = lp[0];
            const float a = ampEnv.getNextSample() * vel * 0.5f;
            for (int c = 0; c < out.getNumChannels(); ++c) out.addSample(c, start + i, s * a);
            if (!ampEnv.isActive()) { clearCurrentNote(); break; }
        }
    }
};

struct Sound : juce::SynthesiserSound
{
    bool appliesToNote(int) override { return true; }
    bool appliesToChannel(int) override { return true; }
};

} // namespace bloom

struct Bloom : SWEffect
{
    static Layout layout()
    {
        Layout l;
        l.add(choice("ratio", "Ratio", bloom::ratios, 1));
        l.add(param("index", "FM Amount", 0, 10, 2.5f));
        l.add(param("isus", "FM Sustain", 0, 1, 0.25f));
        l.add(param("idec", "FM Decay", 0.01f, 5, 0.6f, "s", 0.5f));
        l.add(param("fb", "Feedback", 0, 1, 0.1f));
        l.add(param("fine", "Fine", -50, 50, 0, "ct"));
        l.add(param("tone", "Tone", 0, 1, 0.5f));
        l.add(param("vel", "Velocity > FM", 0, 1, 0.6f));
        l.add(param("a", "Attack", 0.001f, 5, 0.003f, "s", 0.3f));
        l.add(param("d", "Decay", 0.001f, 8, 1.2f, "s", 0.5f));
        l.add(param("s", "Sustain", 0, 1, 0.4f));
        l.add(param("r", "Release", 0.001f, 8, 0.5f, "s", 0.6f));
        l.add(param("gain", "Volume", -36, 6, -6, "dB"));
        return l;
    }

    Bloom() : SWEffect(layout(), true)
    {
        for (int i = 0; i < 16; ++i) { auto* v = new bloom::Voice(); v->p = &p; synth.addVoice(v); }
        synth.addSound(new bloom::Sound());
    }

    bool acceptsMidi() const override { return true; }
    double getTailLengthSeconds() const override { return 8.0; }
    void prepareToPlay(double sr, int) override { synth.setCurrentPlaybackSampleRate(sr); }

    void processBlock(juce::AudioBuffer<float>& buf, juce::MidiBuffer& midi) override
    {
        juce::ScopedNoDenormals nd;
        p.ratio = bloom::ratioValue(geti("ratio")); p.index = get("index"); p.idxSustain = get("isus"); p.idxDecay = get("idec");
        p.feedback = get("fb"); p.fine = get("fine"); p.tone = get("tone"); p.velIndex = get("vel");
        p.amp = { get("a"), get("d"), get("s"), get("r") };
        buf.clear();
        synth.renderNextBlock(buf, midi, 0, buf.getNumSamples());
        buf.applyGain(juce::Decibels::decibelsToGain(get("gain")));
    }

    bloom::Params p {};
    juce::Synthesiser synth;
};
SW_ENTRY(Bloom)
