---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AudioSampleRateSetting.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AudioSampleRateSetting.html"
source_sha256: fd068eb6554ab82b597375af5f35a5b4cac2f1adcfa85356df9e8a17ef058a85
---

# AudioSampleRateSetting

enumeration

## Declaration

```csharp

```

### Description

The sample rate setting used within the AudioImporter. This defines the sample rate conversion of audio on import.

### Properties

| Property | Description |
| --- | --- |
| [PreserveSampleRate](AudioSampleRateSetting.PreserveSampleRate.md) | Do not change the sample rate of the imported audio file. The sample rate will be preserved for the imported AudioClip. |
| [OptimizeSampleRate](AudioSampleRateSetting.OptimizeSampleRate.md) | Let Unity deduce the optimal sample rate for the AudioClip being imported. The audio file will be analysed and a minimal sample rate chosen while still preserving audio quality. |
| [OverrideSampleRate](AudioSampleRateSetting.OverrideSampleRate.md) | Override the sample rate of the imported audio file with a custom value. |
