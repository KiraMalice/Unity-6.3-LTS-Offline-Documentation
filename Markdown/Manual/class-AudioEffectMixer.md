---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/class-AudioEffectMixer.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/class-AudioEffectMixer.html"
source_sha256: f4b963928a0c94d2bc77af3d2f568c25925072f62b2af728f710ca058df5124f
---

# Use audio effects

You can modify the output of [Audio Mixer](class-AudioMixer.md) components by applying **Audio Effects**. These can filter the frequency ranges of the sound or apply reverb and other effects.

## Add audio effects to your mixer

To add an audio effect to your Audio Mixer, in the component, select **Add Effect**. Unity shows you a list of the following effects you can add to your mixer:

- [LowPass](class-AudioLowPassEffect.md)
- [HighPass](class-AudioHighPassEffect.md)
- [Echo](class-AudioEchoEffect.md)
- [Flange](class-AudioFlangeEffect.md)
- [Distortion](class-AudioDistortionEffect.md)
- [Normalize](class-AudioNormalizeEffect.md)
- [Param EQ](class-AudioParamEQEffect.md)
- [Pitch Shifter](class-AudioPitchShifterEffect.md)
- [Chorus](class-AudioChorusEffect.md)
- [Compressor](class-AudioCompressor.md)
- [SFX Reverb](class-AudioReverbEffect.md)
- [LowPass Simple](class-AudioLowPassSimpleEffect.md)
- [HighPass Simple](class-AudioHighPassSimpleEffect.md)

## Profile your audio effects

Though highly optimized, some filters are still CPU intensive. You can monitor audio CPU usage in the [profiler](Profiler.md) under the **Audio** tab.

## Reorder audio effects

The ordering of the components is important, since it reflects the order in which the effects will be applied to the source audio. For example, in the image below, the Music section of an Audio Mixer is modified first by a Lowpass effect and then a compressor Effect, Flange Effect and so on.

![The Audio Mixer window displays Audio Groups called Master, Music, Reverb, and Effects. The Music group has multiple effect components, including a Compressor, Low Pass, High Pass, and Flange effects.](../../uploads/Main/AudioMixer1.png)


The Audio Mixer window displays Audio Groups called Master, Music, Reverb, and Effects. The Music group has multiple effect components, including a Compressor, Low Pass, High Pass, and Flange effects.

To change the order of these and any other components, open a context menu in the inspector and select the *Move Up* or *Move Down* commands.

AudioEffectMixer
