---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/class-AudioLowPassEffect.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/class-AudioLowPassEffect.html"
source_sha256: fe85941b92eec6a9e4c2e4ba084960fa8f706c5663a2b82e76da7651f4e7f8f7
---

# Audio Low Pass Effect

The **Audio Low Pass Effect** passes low frequencies of an [AudioMixer](class-AudioMixer.md) group while removing frequencies higher than the **Cutoff Frequency**.

## Properties

![The AudioGroup Inspector displays the configurable properties of an Audio Low Pass Effect.](../../uploads/Main/AudioLowPassEffect.png)


The AudioGroup Inspector displays the configurable properties of an Audio Low Pass Effect.

| ***Property:*** | ***Function:*** |
| --- | --- |
| **Cutoff freq** | Lowpass cutoff frequency in Hertz (range 10.0 to 22000.0, default = 5000.0). |
| **Resonance** | Lowpass resonance quality value (range 1.0 to 10.0, default = 1.0). |

## Details

The **Resonance** (short for Lowpass Resonance Quality Factor) determines how much the filter’s self-resonance is dampened. Higher lowpass resonance quality indicates a lower rate of energy loss, that is the oscillations die out more slowly.

AudioLowPassEffect
