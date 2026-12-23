---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Quaternion.FromToRotation.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Quaternion.FromToRotation.html"
source_sha256: c7b2d1186625e8c9f518fc01b291a3fe8d0404f7c9fd6357e60807246494f918
---

# [Quaternion](Quaternion.md).FromToRotation

[Switch to Manual](../Manual/class-Quaternion.md "Go to Quaternion Component in the Manual")

## Declaration

```csharp
public static Quaternion FromToRotation(Vector3 fromDirection,
Vector3 toDirection);
```

### Parameters

| Parameter | Description |
| --- | --- |
| fromDirection | A non-unit or unit vector representing a direction axis to rotate. |
| toDirection | A non-unit or unit vector representing the target direction axis. |

### Returns

**Quaternion**
A unit quaternion which rotates from `fromDirection` to `toDirection`.

### Description

Creates a rotation from `fromDirection` to `toDirection`.

Use this method to rotate a transform so that one of its axes, such as the y-axis, follows the target direction, `toDirection`, in world space.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Update()
    {
        // Sets the rotation so that the transform's y-axis goes along the global y-axis and the transform's z-axis goes along the global z-axis
        transform.rotation = Quaternion.FromToRotation(transform.up, Vector3.up) * transform.rotation;
        transform.rotation = Quaternion.FromToRotation(transform.forward, Vector3.forward) * transform.rotation;
    }
}
```
