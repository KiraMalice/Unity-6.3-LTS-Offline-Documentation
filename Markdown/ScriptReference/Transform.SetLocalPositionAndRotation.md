---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Transform.SetLocalPositionAndRotation.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Transform.SetLocalPositionAndRotation.html"
source_sha256: ceeb84493cc1a9b020d05ab773079b029a2d53b7a31142aeaa512d9d1720c386
---

# [Transform](Transform.md).SetLocalPositionAndRotation

[Switch to Manual](../Manual/class-Transform.md "Go to Transform Component in the Manual")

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

When setting both the position and rotation of a transform, calling this method is slightly more efficient than assigning to [Transform.localPosition](Transform-localPosition.md) and [Transform.localRotation](Transform-localRotation.md) individually.  
  
If the transform has no parent, then calling this is equivalent to calling [Transform.SetPositionAndRotation](Transform.SetPositionAndRotation.md).
