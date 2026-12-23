---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ModelImporter-defaultClipAnimations.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ModelImporter-defaultClipAnimations.html"
source_sha256: bf639fada76fabfcee61f4dd1816db15b94aa398eb52d1cd779308e27df0274d
---

# [ModelImporter](ModelImporter.md).defaultClipAnimations

## Declaration

```csharp
public ModelImporterClipAnimation[] defaultClipAnimations;
```

### Description

Generate a list of all default animation clip based on TakeInfo.

Additional resources: [ModelImporterClipAnimation](ModelImporterClipAnimation.md). Additional resources: [TakeInfo](TakeInfo.md).

```csharp
using UnityEngine;
using UnityEditor;


public class CreateAnimationClip : AssetPostprocessor
{
    void OnPreprocessAnimation()
    {
        ModelImporter modelImporter = assetImporter as ModelImporter;
        modelImporter.clipAnimations = modelImporter.defaultClipAnimations;
    }
}
```
