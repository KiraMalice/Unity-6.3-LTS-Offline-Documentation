---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TransformHandle.SetLocalPositionAndRotation.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TransformHandle.SetLocalPositionAndRotation.html"
source_sha256: 7d0bab2bf258f5cc9fa4037dc39fe0eee487721c2609c99e3ca8d0c1f10c5ad6
---

# [TransformHandle](TransformHandle.md).SetLocalPositionAndRotation

[Switch to Manual](../Manual/class-TransformHandle.md "Go to TransformHandle Component in the Manual")

## Declaration

```csharp
public void SetLocalPositionAndRotation(Vector3 localPosition,
Quaternion localRotation);
```

### Parameters

| Parameter | Description |
| --- | --- |
| localPosition | The local space position to apply to the transform. |
| localRotation | The local space rotation to apply to the transform. |

### Description

Sets the position and rotation of the Transform component in local space (i.e. relative to its parent transform).

When setting both the position and rotation of a transform, calling this method is slightly more efficient than assigning to [TransformHandle.localPosition](TransformHandle-localPosition.md) and [TransformHandle.localRotation](TransformHandle-localRotation.md) individually.  
  
If the transform has no parent, then calling this is equivalent to calling [TransformHandle.SetPositionAndRotation](TransformHandle.SetPositionAndRotation.md).
