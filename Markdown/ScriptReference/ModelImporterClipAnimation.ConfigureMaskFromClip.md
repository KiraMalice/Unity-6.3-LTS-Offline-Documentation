---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ModelImporterClipAnimation.ConfigureMaskFromClip.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ModelImporterClipAnimation.ConfigureMaskFromClip.html"
source_sha256: a5729a125a5c282f38b697b9d1aec4f65e17275887a583fd3fe4d1924339e376
---

# [ModelImporterClipAnimation](ModelImporterClipAnimation.md).ConfigureMaskFromClip

## Declaration

```csharp
public void ConfigureMaskFromClip(ref AvatarMask mask);
```

### Parameters

| Parameter | Description |
| --- | --- |
| mask | [AvatarMask](AvatarMask.md) to which the masking values will be saved. |

### Description

Copy the current masking settings from the clip to an [AvatarMask](AvatarMask.md).

When writing an [AssetPostprocessor](AssetPostprocessor.md), use this method to copy the [AvatarMask](AvatarMask.md) from your clip configuration so that you can modify it.  
  
Note: you will need to use [ModelImporterClipAnimation.ConfigureClipFromMask](ModelImporterClipAnimation.ConfigureClipFromMask.md) to apply the [AvatarMask](AvatarMask.md) back on the [ModelImporterClipAnimation](ModelImporterClipAnimation.md)  
  
See also: [ModelImporterClipAnimation.ConfigureClipFromMask](ModelImporterClipAnimation.ConfigureClipFromMask.md).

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
