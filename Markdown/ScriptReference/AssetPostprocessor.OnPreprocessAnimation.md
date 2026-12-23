---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetPostprocessor.OnPreprocessAnimation.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetPostprocessor.OnPreprocessAnimation.html"
source_sha256: 9b018d27abee293df48b48ce8baf836d5fd5dfc08da6954e8e381f959f6933e0
---

# [AssetPostprocessor](AssetPostprocessor.md).OnPreprocessAnimation()

## Declaration

```csharp

```

### Description

Add this function to a subclass to get a notification just before animation from a model (.fbx, .mb file etc.) is imported.

This lets you control the import settings through code.

```csharp
using UnityEngine;
using UnityEditor;

public class Example : AssetPostprocessor
{
    // Increment the version number, when the AssetPostprocessors code/behavior is changed
    static readonly uint k_Version = 0;
    public override uint GetVersion() { return k_Version; }

    void OnPreprocessAnimation()
    {
        ModelImporter modelImporter = assetImporter as ModelImporter;
        modelImporter.clipAnimations = modelImporter.defaultClipAnimations;
    }
}
```
