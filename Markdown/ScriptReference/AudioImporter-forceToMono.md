---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AudioImporter-forceToMono.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AudioImporter-forceToMono.html"
source_sha256: 7254939ff835d4f2700fe3c6cc7d2a94eb5c7773a9c047d601ef73a9a308e8b5
---

# [AudioImporter](AudioImporter.md).forceToMono

## Declaration

```csharp
public bool forceToMono;
```

### Description

Force audioclips to mono sound type, so all audio plays through a single channel.

```csharp
using UnityEngine;
using UnityEditor;

public class Example : AssetPostprocessor
{
    void OnPreprocessAudio()
    {
        AudioImporter audioImporter = assetImporter as AudioImporter;
        if (assetPath.Contains("mono"))
        {
            audioImporter = assetImporter as AudioImporter;
            audioImporter.forceToMono = true;
        }
    }
}
```
