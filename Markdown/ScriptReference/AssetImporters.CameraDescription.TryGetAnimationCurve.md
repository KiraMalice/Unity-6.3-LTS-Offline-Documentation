---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetImporters.CameraDescription.TryGetAnimationCurve.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetImporters.CameraDescription.TryGetAnimationCurve.html"
source_sha256: 8c4d75df8cb00d42f892869efabfd3aef9249b3fc527004c600a8d252659d758
---

# [CameraDescription](AssetImporters.CameraDescription.md).TryGetAnimationCurve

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
| propertyName | The name of the camera property. |
| value | The retrieved AnimationCurve, if one exists for the specified camera property. |

### Returns

**bool**
Returns true if the camera property is animated. Returns false otherwise.

### Description

Retrieves the AnimationCurve for an animated camera property in a specific AnimationClip.
