---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetPostprocessor.OnPreprocessAudio.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetPostprocessor.OnPreprocessAudio.html"
source_sha256: 068116727a317b0fb75b9b177ce58c532255d9e4d77f97631049776f7ad7f5e7
---

# [AssetPostprocessor](AssetPostprocessor.md).OnPreprocessAudio()

## Declaration

```csharp

```

### Description

Add this function to a subclass to get a notification just before an audio clip is being imported.

This lets you control the import settings trough code.

```csharp
using System.Collections;
using System.Collections.Generic;
using UnityEditor;
using UnityEngine;

public class MyAudioPostprocessor : AssetPostprocessor
{
    // Increment the version number, when the AssetPostprocessors code/behavior is changed
    static readonly uint k_Version = 0;
    public override uint GetVersion() { return k_Version; }

    void OnPreprocessAudio()
    {
        if (assetPath.Contains("mono"))
        {
            AudioImporter audioImporter = (AudioImporter)assetImporter;
            audioImporter.forceToMono = true;
        }
    }
}
```
