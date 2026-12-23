---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TransformHandle.GetLocalPositionAndRotation.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TransformHandle.GetLocalPositionAndRotation.html"
source_sha256: 5c81933e0298db97f24e1e62e383a923f6d10e81e7bd5d0b27d753d6a9a8ea26
---

# [TransformHandle](TransformHandle.md).GetLocalPositionAndRotation

[Switch to Manual](../Manual/class-TransformHandle.md "Go to TransformHandle Component in the Manual")

## Declaration

```csharp
public void GetLocalPositionAndRotation(out Vector3 localPosition,
out Quaternion localRotation);
```

### Parameters

| Parameter | Description |
| --- | --- |
| localPosition | Out parameter that will receive the position of the transform in local space. |
| localRotation | Out parameter that will receive the rotation of the transform in local space. |

### Description

Updates the value of the out parameters `localPosition` and `localRotation` with the transform's current `position` and `rotation` in local space (that is, relative to its parent's `transformHandle`).

**Note**: When getting both the `localPosition` and `localRotation` of a `TransformHandle`, calling this method is slightly more efficient than querying [TransformHandle.localPosition](TransformHandle-localPosition.md) and [TransformHandle.localRotation](TransformHandle-localRotation.md) individually.  
  
If the transform has no parent, then calling this is equivalent to calling [TransformHandle.GetPositionAndRotation](TransformHandle.GetPositionAndRotation.md).  
  
The typical usage for this method is to retrieve a transform's `position` and `rotation` in local space, to either display them or evaluate them. For example:  
  
 `transformHandle.GetLocalPositionAndRotation(out Vector3 localPosition, out Quaternion localRotation)`  
  
The following example logs the position and rotation of a `GameObject`'s `TransformHandle` in local space.

```csharp
using UnityEngine;

// Attach this script to a GameObject as a component.
public class GetLocalPositionAndRotationExample : MonoBehaviour
{
    void Start()
    {
        // transformHandle refers to the TransformHandle of the GameObject this script is attached to.
        transformHandle.GetLocalPositionAndRotation(out Vector3 localPosition, out Quaternion localRotation);

        // We will convert the rotation Quaternion to Euler angles for readability.
        Debug.Log($"{name} is located at {localPosition}, and has the rotation {localRotation.eulerAngles} relative to its parent.");
    }
}
```

Additional resources: [Quaternion](Quaternion.md), [Vector3](Vector3.md).
