---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/class-AudioParamEQEffect.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/class-AudioParamEQEffect.html"
source_sha256: 2db5ae2bcbb86169fdbcfc83dbb5c554bc5485e3b4374615ac976309d3a29297
---

# Audio Parametric Equalizer Effect

The **Audio Param EQ Effect** is used to alter the frequency response of an audio system using linear filters.

## Properties

![The AudioGroup Inspector displays the configurable properties of an Audio Parametric Equalizer Effect.](../../uploads/Main/AudioParamEQEffect.png)


The AudioGroup Inspector displays the configurable properties of an Audio Parametric Equalizer Effect.

| ***Property:*** | ***Function:*** |
| --- | --- |
| **Center freq** | The frequency in Hertz where the gain is applied (range 20.0 to 22000.0, default = 8000.0 Hz). |
| **Octave Range** | The number of Octaves over which the gain is applied (Centered on the Center Frequency) (range 0.20 to 5.00, default = 1.0 octave). |
| **Frequency Gain** | The gain applied (range 0.05 to 3.00, default = 1.00 - no gain applied). |

## Details

![The graph displays the effect of the configured gain over the frequency range of the audio output.](../../uploads/Main/AudioParamEQEffect2.png)


The graph displays the effect of the configured gain over the frequency range of the audio output.

AudioParamEQEffect
