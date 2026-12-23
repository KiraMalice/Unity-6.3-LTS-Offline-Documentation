---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetImporters.LightDescription.HasAnimationCurveInClip.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetImporters.LightDescription.HasAnimationCurveInClip.html"
source_sha256: ca65fdf54fc9652b4b56c29ed3d0ccde87e3fc2657ffd559e3acc3aa369fc050
---

# [LightDescription](AssetImporters.LightDescription.md).HasAnimationCurveInClip

## Declaration

```csharp
public bool HasAnimationCurveInClip(string clipName,
string propertyName);
```

### Parameters

| Parameter | Description |
| --- | --- |
| propertyName | The name of the light's animated property. |
| clipName | The name of the AnimationClip. |

### Returns

**bool**
Returns true if the light property is animated. Returns false otherwise.

### Description

Checks if a light property is animated in a specific AnimationClip.
