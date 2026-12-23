---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetModificationProcessor.FileModeChanged.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetModificationProcessor.FileModeChanged.html"
source_sha256: f5ea9762bb9c23a14501807ef230d72b33ba31fcb63f6ad7c06aaa0e799f9f68
---

# [AssetModificationProcessor](AssetModificationProcessor.md).FileModeChanged(string[],VersionControl.FileMode)

## Declaration

```csharp

```

### Description

Unity calls this method when file mode has been changed for one or more files.

Array of strings specifies changed files. [FileMode](VersionControl.FileMode.md) specifies new file mode. This method must be static if implemented.

```csharp
using UnityEngine;
using UnityEditor.VersionControl;

class CustomAssetModificationProcessor : UnityEditor.AssetModificationProcessor
{
    static void FileModeChanged(string[] paths, FileMode mode)
    {
        Debug.Log($"{nameof(FileModeChanged)} ({mode}):");
        foreach (var path in paths)
            Debug.Log(path);
    }
}
```
