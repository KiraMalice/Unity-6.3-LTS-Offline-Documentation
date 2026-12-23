---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/class-AudioCompressor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/class-AudioCompressor.html"
source_sha256: 7184f81e90b3a9c6b39d1dffa0c798a5f23787c6b8d5dfc636ba1c80c085df3a
---

# Audio Compressor Effect

The **Audio Compressor Effect** reduces the volume of loud sounds or amplifies quiet sounds by narrowing or “compressing” an audio signal’s dynamic range.

This compressor is a limiter with a fixed ratio of ∞:1. This means that the compressor clamps the signal output when it reaches the threshold.

## Properties

![The AudioGroup Inspector displays the configurable properties of an Audio Compressor Effect.](../../uploads/Main/AudioCompressorEffect.png)


The AudioGroup Inspector displays the configurable properties of an Audio Compressor Effect.

| ***Property:*** | ***Function:*** |
| --- | --- |
| **Threshold** | Threshold level in dB (range 0 to –60dB, default = 0dB). |
| **Attack** | The rate the effect is applied in ms. (range 10.0 to 200.0 ms, default = 50.0 ms). |
| **Release** | The rate the effect is released in ms. (range 20.0 to 1000.0 ms, default = 50.0 ms). |
| **Make up gain** | Make up gain level in dB (range 0 to 30dB, default = 0dB). |

AudioCompressor
