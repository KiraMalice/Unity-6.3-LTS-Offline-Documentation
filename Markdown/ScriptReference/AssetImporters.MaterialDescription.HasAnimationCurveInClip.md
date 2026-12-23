---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetImporters.MaterialDescription.HasAnimationCurveInClip.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetImporters.MaterialDescription.HasAnimationCurveInClip.html"
source_sha256: 9e40b2f25f1881f4cdadd6315ffb88370fb68270e52cce7d24a6885dc2f062ef
---

# [MaterialDescription](AssetImporters.MaterialDescription.md).HasAnimationCurveInClip

## Declaration

```csharp
public bool HasAnimationCurveInClip(string clipName,
string propertyName);
```

### Parameters

| Parameter | Description |
| --- | --- |
| propertyName | Name of the material's animated property. |
| clipName | The name of the AnimationClip. |

### Returns

**bool**
Returns true if the material property is animated. Returns false otherwise.

### Description

Checks if a material property is animated in a specific AnimationClip.
