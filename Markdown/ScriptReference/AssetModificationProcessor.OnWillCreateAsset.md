---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetModificationProcessor.OnWillCreateAsset.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetModificationProcessor.OnWillCreateAsset.html"
source_sha256: 8d8882f9f7832dd52f6552d5f6210ba9546a9c7cb5609aed4fde6d7e14c2a6f8
---

# [AssetModificationProcessor](AssetModificationProcessor.md).OnWillCreateAsset(string)

## Declaration

```csharp

```

### Description

Unity calls this method when it is about to create an Asset you haven't imported (for example, *.meta* files).

```csharp
using UnityEngine;

public class CustomAssetModificationProcessor : UnityEditor.AssetModificationProcessor
{
    static void OnWillCreateAsset(string path)
    {
        Debug.Log("Asset is being created at: " + path);
    }
}
```
