---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetImporters.LightDescription.TryGetAnimationCurve.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetImporters.LightDescription.TryGetAnimationCurve.html"
source_sha256: 0325effdc48c51bfa6d4523b28ba5ab7348eddb7dee845deb8c8a5115565dd58
---

# [LightDescription](AssetImporters.LightDescription.md).TryGetAnimationCurve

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
| propertyName | The name of the light property. |
| value | The retrieved AnimationCurve, if one exists for the specified light property. |

### Returns

**bool**
Returns true if the light property is animated. Returns false otherwise.

### Description

Retrieves the AnimationCurve for an animated light property in a specific AnimationClip.
