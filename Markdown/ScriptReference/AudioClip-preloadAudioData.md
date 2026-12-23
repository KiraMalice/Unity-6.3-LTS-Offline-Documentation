---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AudioClip-preloadAudioData.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AudioClip-preloadAudioData.html"
source_sha256: 27bda57c18e06cff4a2d8cde556def855456f121745871e215ee11c5111943a6
---

# [AudioClip](AudioClip.md).preloadAudioData

[Switch to Manual](../Manual/class-AudioClip.md "Go to AudioClip Component in the Manual")

## Declaration

```csharp
public bool preloadAudioData;
```

### Description

Enable this property in the Inspector to preload audio data from the audio clip when loading the clip Asset (Read Only).

This can help prevent delays when you play an audio clip because the data is already loaded. If you disable this property, you need to call [AudioClip.LoadAudioData](AudioClip.LoadAudioData.md) to load the data before you play the clip. Properties like length, channels, and format are available before Unity loads the audio data.
You can’t change this property during runtime. To change this setting before you enter Play mode, set **Preload Audio Data** in the Inspector of the audio clip or use [AudioImporterSampleSettings.preloadAudioData](AudioImporterSampleSettings-preloadAudioData.md).
