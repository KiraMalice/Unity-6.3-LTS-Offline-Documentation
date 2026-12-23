---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetImporters.MaterialDescription.TryGetAnimationCurve.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetImporters.MaterialDescription.TryGetAnimationCurve.html"
source_sha256: b0f16d8d0146f5898efcbf36d328a4e2e3da325b04fbab18e6421374a2ce5ee1
---

# [MaterialDescription](AssetImporters.MaterialDescription.md).TryGetAnimationCurve

## Declaration

```csharp
public bool TryGetAnimationCurve(string clipName,
string propertyName,
out AnimationCurve value);
```

### Parameters

| Parameter | Description |
| --- | --- |
| clipName | The name of the AnimationClip. |
| propertyName | The name of the material property. |
| value | The retrieved AnimationCurve, if one exists for the specified material property. |

### Returns

**bool**
Returns true if the material property is animated. Returns false otherwise.

### Description

Retrieves the AnimationCurve for an animated material property in a specific AnimationClip.
