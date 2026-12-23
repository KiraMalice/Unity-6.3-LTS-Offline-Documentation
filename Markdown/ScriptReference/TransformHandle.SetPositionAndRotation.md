---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TransformHandle.SetPositionAndRotation.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TransformHandle.SetPositionAndRotation.html"
source_sha256: bc75e3674b2bac23fb0d876e42f0c78ba4e6cfd8b21b64ac44f2f2dafaf3d1bb
---

# [TransformHandle](TransformHandle.md).SetPositionAndRotation

[Switch to Manual](../Manual/class-TransformHandle.md "Go to TransformHandle Component in the Manual")

## Declaration

```csharp
public void SetPositionAndRotation(Vector3 position,
Quaternion rotation);
```

### Parameters

| Parameter | Description |
| --- | --- |
| position | The world space position to apply to the transform. |
| rotation | The world space rotation to apply to the transform. |

### Description

Sets the world space position and rotation of the transform.

When setting both the position and rotation of a transform, calling this method is more efficient than assigning to [TransformHandle.position](TransformHandle-position.md) and [TransformHandle.rotation](TransformHandle-rotation.md) individually.
