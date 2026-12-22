// Gate — noise gate
#include "Common.h"

struct Gate : SWEffect
{
    static Layout layout()
    {
        Layout l;
        l.add(param("thr", "Threshold", -80, 0, -40, "dB"));
        l.add(param("ratio", "Ratio", 1, 50, 10, ":1", 8));
        l.add(param("att", "Attack", 0.1f, 50, 1, "ms", 5));
        l.add(param("rel", "Release", 5, 1000, 100, "ms", 150));
        l.add(choice("key", "Key", { "Propia", "Sidechain" }));   // Sidechain: another track opens the gate
        return l;
    }
    Gate() : SWEffect(layout(), false, true) {}

    void prepareToPlay(double rate, int block) override { gate.prepare(specFor(rate, block)); sr = rate; env = 0; }
    void processBlock(juce::AudioBuffer<float>& buf, juce::MidiBuffer&) override
    {
        juce::ScopedNoDenormals nd;
        gate.setThreshold(get("thr")); gate.setRatio(get("ratio"));
        gate.setAttack(get("att")); gate.setRelease(get("rel"));
        auto main = getBusBuffer(buf, true, 0);
        if (geti("key") == 1 && getBusCount(true) > 1 && getBus(true, 1)->isEnabled())
        {
            auto key = getBusBuffer(buf, true, 1);
            const float thr = get("thr"), ratio = get("ratio");
            const float a = std::exp(-1.0f / (float) (sr * get("att") * 0.001)), r = std::exp(-1.0f / (float) (sr * get("rel") * 0.001));
            for (int i = 0; i < main.getNumSamples(); ++i)
            {
                const float x = keyLevel(key, i);
                env = x > env ? a * env + (1 - a) * x : r * env + (1 - r) * x;
                const float below = thr - juce::Decibels::gainToDecibels(env, -100.0f);
                const float g = below > 0 ? juce::Decibels::decibelsToGain(juce::jmax(-80.0f, -below * (ratio - 1))) : 1.0f;
                for (int c = 0; c < main.getNumChannels(); ++c) main.setSample(c, i, main.getSample(c, i) * g);
            }
            return;
        }
        juce::dsp::AudioBlock<float> block(main);
        gate.process(juce::dsp::ProcessContextReplacing<float>(block));
    }
    double sr = 44100; float env = 0;
    juce::dsp::NoiseGate<float> gate;
};
SW_ENTRY(Gate)
