---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Transform.GetPositionAndRotation.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Transform.GetPositionAndRotation.html"
source_sha256: 2a44b5c09788719ebe55121523e977ca538318fcf1d4962ea20ee889443a9a0f
---

# [Transform](Transform.md).GetPositionAndRotation

[Switch to Manual](../Manual/class-Transform.md "Go to Transform Component in the Manual")

## Declaration

```csharp
public void GetPositionAndRotation(out Vector3 position,
out Quaternion rotation);
```

### Parameters

| Parameter | Description |
| --- | --- |
| position | Out parameter that will receive the position of the transform in world space. |
| rotation | Out parameter that will receive the rotation of the transform in world space. |

### Description

Updates the value of the out parameters `position` and `rotation` with the transform's current `position` and `rotation` in world space (that is, relative to the scene's origin coordinates).

**Note**: When getting both the `position` and `rotation` of a `Transform`, calling this method is more efficient than querying to [Transform.position](Transform-position.md) and [Transform.rotation](Transform-rotation.md) individually.  
  
The typical usage for this method is to retrieve a transform's `position` and `rotation` in world space, to either display them or evaluate them. For example:  
  
 `transform.GetPositionAndRotation(out Vector3 position, out Quaternion rotation)`  
  
The following example logs the position and rotation of a `GameObject`'s `Transform` in world space.

```csharp
using UnityEngine;

// Attach this script to a GameObject as a component.
public class GetPositionAndRotationExample : MonoBehaviour
{
    void Start()
    {
        // transform refers to the Transform of the GameObject this script is attached to.
        transform.GetPositionAndRotation(out Vector3 position, out Quaternion rotation);

        // We will convert the rotation Quaternion to Euler angles for readability.
        Debug.Log($"{name} is located at {position}, and has the rotation {rotation.eulerAngles}");
    }
}
```

Additional resources: [Quaternion](Quaternion.md), [Vector3](Vector3.md).
