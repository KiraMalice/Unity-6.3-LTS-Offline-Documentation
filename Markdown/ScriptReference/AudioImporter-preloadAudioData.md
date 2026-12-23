---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AudioImporter-preloadAudioData.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AudioImporter-preloadAudioData.html"
source_sha256: 70b2e85bb6d1e3750a0a09cabc947eb2c6d6c747a5512874345dfd282da5319b
---

**Removed**

# [AudioImporter](AudioImporter.md).preloadAudioData

## Declaration

```csharp
Obsolete 

public bool preloadAudioData;
```

### Description

[DEPRECATED]Preloads audio data of the clip when the clip asset is loaded. When this flag is off, scripts have to call AudioClip.LoadAudioData() to load the data before the clip can be played. Properties like length, channels and format are available before the audio data has been loaded.
