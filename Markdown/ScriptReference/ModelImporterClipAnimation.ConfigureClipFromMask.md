---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ModelImporterClipAnimation.ConfigureClipFromMask.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ModelImporterClipAnimation.ConfigureClipFromMask.html"
source_sha256: 3cac3cdb2df2539f1d40c137db14bea57cac3dd4c1a0eacd2fb4eb466d72d962
---

# [ModelImporterClipAnimation](ModelImporterClipAnimation.md).ConfigureClipFromMask

## Declaration

```csharp
public void ConfigureClipFromMask(AvatarMask mask);
```

### Parameters

| Parameter | Description |
| --- | --- |
| mask | [AvatarMask](AvatarMask.md) from which the mask settings will be imported. |

### Description

Copy the mask settings from an [AvatarMask](AvatarMask.md) to the clip configuration.

When writing an [AssetPostprocessor](AssetPostprocessor.md), use this method to copy an [AvatarMask](AvatarMask.md) to your clip configuration.  
  
See also: [ModelImporterClipAnimation.ConfigureMaskFromClip](ModelImporterClipAnimation.ConfigureMaskFromClip.md).

```csharp
using UnityEditor;
using UnityEngine;

public class CopyAvatarMask : AssetPostprocessor
{
    void OnPreprocessAnimation()
    {
        var modelImporter = assetImporter as ModelImporter;

        //Create a new AvatarMask to edit the mask
        var mask = new AvatarMask();
        var clips = modelImporter.clipAnimations;

        //Acquire the mask from the clip
        clips[0].ConfigureMaskFromClip(ref mask);

        //Filter out the first non-root (0) bone
        mask.SetTransformActive(1, false);

        //Apply the mask back to the clip
        clips[0].ConfigureClipFromMask(mask);

        //Apply the clips back to the ModelImporter
        modelImporter.clipAnimations = clips;

        //Destroy the AvatarMask since we're not using it anymore
        Object.DestroyImmediate(mask);
    }
}
```
