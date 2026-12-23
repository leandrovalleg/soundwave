// Squeeze — compressor with parallel mix
#include "Common.h"

struct Squeeze : SWEffect
{
    static Layout layout()
    {
        Layout l;
        l.add(param("thr", "Threshold", -60, 0, -18, "dB"));
        l.add(param("ratio", "Ratio", 1, 20, 4, ":1", 4));
        l.add(param("att", "Attack", 0.1f, 100, 10, "ms", 10));
        l.add(param("rel", "Release", 10, 1000, 120, "ms", 150));
        l.add(param("makeup", "Makeup", 0, 24, 0, "dB"));
        l.add(param("mix", "Mix", 0, 100, 100, "%"));
        l.add(choice("key", "Key", { "Propia", "Sidechain" }));   // Sidechain: another track decides when to compress
        return l;
    }
    Squeeze() : SWEffect(layout(), false, true) {}

    void prepareToPlay(double sr, int block) override
    {
        auto spec = specFor(sr, block);
        comp.prepare(spec); makeup.prepare(spec); dryWet.prepare(spec);
        makeup.setRampDurationSeconds(0.02);
        sr = spec.sampleRate; env = 0;
    }

    void processBlock(juce::AudioBuffer<float>& buf, juce::MidiBuffer&) override
    {
        juce::ScopedNoDenormals nd;
        comp.setThreshold(get("thr")); comp.setRatio(get("ratio"));
        comp.setAttack(get("att")); comp.setRelease(get("rel"));
        makeup.setGainDecibels(get("makeup"));
        dryWet.setWetMixProportion(get("mix") / 100.0f);

        auto main = getBusBuffer(buf, true, 0);   // the buffer also carries the sidechain channels
        juce::dsp::AudioBlock<float> block(main);
        dryWet.pushDrySamples(block);
        juce::dsp::ProcessContextReplacing<float> ctx(block);
        if (geti("key") == 1 && getBusCount(true) > 1 && getBus(true, 1)->isEnabled())
        {
            // same curve as the built-in compressor, but the level comes from the sidechain
            auto key = getBusBuffer(buf, true, 1);
            const float thr = get("thr"), ratio = get("ratio");
            const float a = std::exp(-1.0f / (float) (sr * get("att") * 0.001)), r = std::exp(-1.0f / (float) (sr * get("rel") * 0.001));
            for (int i = 0; i < main.getNumSamples(); ++i)
            {
                const float x = keyLevel(key, i);
                env = x > env ? a * env + (1 - a) * x : r * env + (1 - r) * x;
                const float over = juce::Decibels::gainToDecibels(env, -100.0f) - thr;
                const float g = over > 0 ? juce::Decibels::decibelsToGain(-over * (1 - 1 / ratio)) : 1.0f;
                for (int c = 0; c < main.getNumChannels(); ++c) main.setSample(c, i, main.getSample(c, i) * g);
            }
        }
        else comp.process(ctx);
        makeup.process(ctx);
        dryWet.mixWetSamples(block);
    }
    double sr = 44100; float env = 0;

    juce::dsp::Compressor<float> comp;
    juce::dsp::Gain<float> makeup;
    juce::dsp::DryWetMixer<float> dryWet;
};
SW_ENTRY(Squeeze)
