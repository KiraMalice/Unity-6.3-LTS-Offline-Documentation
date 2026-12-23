---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetModificationProcessor.OnWillSaveAssets.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetModificationProcessor.OnWillSaveAssets.html"
source_sha256: dd4ce5d78f5445cba6b9137ec27bc8b7d5e1b2834e6eeb05f6657612163f7dfd
---

# [AssetModificationProcessor](AssetModificationProcessor.md).OnWillSaveAssets(string[])

## Declaration

```csharp

```

### Description

This is called by Unity when it is about to write serialized assets or Scene files to disk.

If it is implemented, it allows you to override which files are written by returning an array
containing a subset of the pathnames which have been passed by Unity. Note that this function is static.

```csharp
using UnityEngine;
using UnityEditor;
using System.Collections;

public class FileModificationWarning : AssetModificationProcessor
{
    static string[] OnWillSaveAssets(string[] paths)
    {
        Debug.Log("OnWillSaveAssets");
        foreach (string path in paths)
            Debug.Log(path);
        return paths;
    }
}
```
