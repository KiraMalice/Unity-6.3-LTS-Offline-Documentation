---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/class-AudioLowPassSimpleEffect.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/class-AudioLowPassSimpleEffect.html"
source_sha256: 95ba393f2597f0ee50bd73a411bb892081d6ba482e4af0569b1adb548070a1cf
---

# Audio Low Pass Simple Effect

The **Audio Low Pass Simple Effect** passes low frequencies of an [AudioMixer](class-AudioMixer.md) group while removing frequencies higher than the **Cutoff Frequency**.

## Properties

![The AudioGroup Inspector displays the configurable property of an Audio Low Pass Simple Effect.](../../uploads/Main/AudioLowPassSimpleEffect.png)


The AudioGroup Inspector displays the configurable property of an Audio Low Pass Simple Effect.

| ***Property:*** | ***Function:*** |
| --- | --- |
| **Cutoff freq** | Lowpass cutoff frequency in Hertz (range 10.0 to 22000.0, default = 5000.0). |

## Details

The **Resonance** (short for Lowpass Resonance Quality Factor) determines how much the filter’s self-resonance is dampened. Higher lowpass resonance quality indicates a lower rate of energy loss, that is the oscillations die out more slowly.

For additional control over the resonance value of the low pass filter use the [Audio Low Pass effect](class-AudioLowPassEffect.md).

AudioLowPassSimpleEffect
