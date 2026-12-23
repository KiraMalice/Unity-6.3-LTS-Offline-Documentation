---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Transform.SetPositionAndRotation.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Transform.SetPositionAndRotation.html"
source_sha256: ba993df55337c8bd171dbe50b68cba31d978cc770304f03a53b885ca1ff70f25
---

# [Transform](Transform.md).SetPositionAndRotation

[Switch to Manual](../Manual/class-Transform.md "Go to Transform Component in the Manual")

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

Sets the world space position and rotation of the Transform component.

When setting both the position and rotation of a transform, calling this method is more efficient than assigning to [Transform.position](Transform-position.md) and [Transform.rotation](Transform-rotation.md) individually.
