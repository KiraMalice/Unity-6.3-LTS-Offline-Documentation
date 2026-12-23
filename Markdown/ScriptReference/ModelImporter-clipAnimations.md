---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ModelImporter-clipAnimations.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ModelImporter-clipAnimations.html"
source_sha256: 3f701fda847bb312ecac8ab5c419e31f7859de2a58135ccc663f866801fa5797
---

# [ModelImporter](ModelImporter.md).clipAnimations

## Declaration

```csharp
public ModelImporterClipAnimation[] clipAnimations;
```

### Description

Animation clips to split animation into. Additional resources: [ModelImporterClipAnimation](ModelImporterClipAnimation.md).

When you import a file for the first time clipAnimations will be always empty.
If you need to populate clipAnimations before the first import you can use an [AssetPostprocessor](AssetPostprocessor.md) and override [AssetPostprocessor.OnPreprocessAnimation](AssetPostprocessor.OnPreprocessAnimation.md).

```csharp
using UnityEditor;
using UnityEngine;

public class CreateAnimationClip : AssetPostprocessor
{
    void OnPreprocessAnimation()
    {
        var modelImporter = assetImporter as ModelImporter;
        modelImporter.clipAnimations = modelImporter.defaultClipAnimations;
    }
}
```
