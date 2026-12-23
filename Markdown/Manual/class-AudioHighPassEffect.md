---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/class-AudioHighPassEffect.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/class-AudioHighPassEffect.html"
source_sha256: 3defc2c9f43ed1d9f30f626c80cdf9d417bee9f8e93b37d466e6730d41a611fe
---

# Audio High Pass Effect

The **Highpass Effect** passes high frequencies of an AudioMixer group and cuts off signals with frequencies lower than the **Cutoff Frequency**.

## Properties

![The AudioGroup Inspector displays the configurable properties of an Audio High Pass Effect.](../../uploads/Main/AudioHighPassEffect.png)


The AudioGroup Inspector displays the configurable properties of an Audio High Pass Effect.

| ***Property:*** | ***Function:*** |
| --- | --- |
| **Cutoff freq** | Highpass cutoff frequency in Hertz (range 10.0 to 22000.0, default = 5000.0). |
| **Resonance** | Highpass resonance quality value (range 1.0 to 10.0, default = 1.0). |

## Details

The **Resonance** (short for Highpass Resonance Quality Factor) determines how much the filter’s self-resonance is dampened. Higher highpass resonance quality indicates a lower rate of energy loss, that is the oscillations die out more slowly.

AudioHighPassEffect
