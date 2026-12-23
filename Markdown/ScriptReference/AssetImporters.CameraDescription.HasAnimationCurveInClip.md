---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetImporters.CameraDescription.HasAnimationCurveInClip.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetImporters.CameraDescription.HasAnimationCurveInClip.html"
source_sha256: 0f5157ab552351c496813b7e51db4f59f9b74332fa3c36090341512ab0889fcd
---

# [CameraDescription](AssetImporters.CameraDescription.md).HasAnimationCurveInClip

## Declaration

```csharp
public bool HasAnimationCurveInClip(string clipName,
string propertyName);
```

### Parameters

| Parameter | Description |
| --- | --- |
| propertyName | Name of the camera's animated property. |
| clipName | The name of the AnimationClip. |

### Returns

**bool**
Returns true if the camera property is animated. Returns false otherwise.

### Description

Checks if a camera property is animated in a specific AnimationClip.
