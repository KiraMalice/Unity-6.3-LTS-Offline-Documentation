---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AudioImporterSampleSettings-preloadAudioData.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AudioImporterSampleSettings-preloadAudioData.html"
source_sha256: 44f8952cec2692b14ebb219a4ac6987300ad2dc01d887a4e08ece9ef07a93668
---

# [AudioImporterSampleSettings](AudioImporterSampleSettings.md).preloadAudioData

## Declaration

```csharp
public bool preloadAudioData;
```

### Description

Preloads audio data of the clip when the clip asset is loaded. When this flag is off, scripts have to call AudioClip.LoadAudioData() to load the data before the clip can be played. Properties like length, channels and format are available before the audio data has been loaded.
