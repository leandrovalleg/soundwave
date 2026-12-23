// Headless screen test: does the screen react to audio? ./<Name>HWTest out_dir
#include <juce_audio_processors/juce_audio_processors.h>
#include <juce_gui_basics/juce_gui_basics.h>
juce::AudioProcessor* JUCE_CALLTYPE createPluginFilter();
static long diff(const juce::Image& a, const juce::Image& b)
{
    long n = 0;
    for (int y = 0; y < a.getHeight(); ++y) for (int x = 0; x < a.getWidth(); ++x)
    { auto p = a.getPixelAt(x, y), q = b.getPixelAt(x, y); n += std::abs(p.getRed() - q.getRed()) + std::abs(p.getGreen() - q.getGreen()) > 40; }
    return n;
}
int main(int, char** argv)
{
    juce::ScopedJuceInitialiser_GUI gui;
    std::unique_ptr<juce::AudioProcessor> p(createPluginFilter());
    p->setPlayConfigDetails(2, 2, 48000, 512); p->prepareToPlay(48000, 512);
    std::unique_ptr<juce::AudioProcessorEditor> ed(p->createEditor());
    auto* timer = dynamic_cast<juce::Timer*>(ed.get());
    juce::AudioBuffer<float> buf(2, 512); juce::MidiBuffer midi; double ph = 0; juce::Random rng;
    auto run = [&](bool loud, int blocks)
    {
        for (int b = 0; b < blocks; ++b)
        {
            midi.clear(); if (loud && b % 8 == 0) midi.addEvent(juce::MidiMessage::noteOn(1, 48 + b % 24, 1.0f), 0);
            for (int i = 0; i < 512; ++i, ph += 226.0 / 48000) for (int c = 0; c < 2; ++c) buf.setSample(c, i, loud ? 0.6f * (float) std::sin(ph * 6.2832) + 0.15f * (rng.nextFloat() * 2 - 1) : 0.0f);
            p->processBlock(buf, midi);
            if (b % 3 == 0) timer->timerCallback();
        }
    };
    auto snap = [&] { return ed->createComponentSnapshot(ed->getLocalBounds(), true, 1.0f); };
    run(false, 60); auto a = snap(); juce::Thread::sleep(400);
    run(false, 30); auto b = snap(); juce::Thread::sleep(400);
    run(true, 30);  auto c = snap();
    juce::File dir(argv[1]); juce::PNGImageFormat png;
    for (auto [n, im] : { std::pair { "quiet", b }, std::pair { "loud", c } })
    { juce::FileOutputStream s(dir.getChildFile(p->getName() + "_" + n + ".png")); s.setPosition(0); s.truncate(); png.writeImageToStream(im, s); }
    printf("%s time-diff %ld  audio-diff %ld\n", p->getName().toRawUTF8(), diff(a, b), diff(b, c));
}
