---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Mathf.Atan2.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Mathf.Atan2.html"
source_sha256: 73a5f796b0aa707405e56a0cfdd162b0b8d36e9145bba5f2b9ab8c86ad6d4486
---

# [Mathf](Mathf.md).Atan2

[Switch to Manual](../Manual/class-Mathf.md "Go to Mathf Component in the Manual")

## Declaration

```csharp
public static float Atan2(float y,
float x);
```

### Parameters

| Parameter | Description |
| --- | --- |
| y | Y-component of the input 2D vector. |
| x | X-component of the input 2D vector. |

### Returns

**float**
Angle in radians between the (`x`,`y`) vector and the (1,0) unit vector, in the range [-Pi, Pi].

### Description

Returns the angle in radians whose [Tan](Mathf.Tan.md) is `y/x`.

Return value is the angle between the x-axis unit vector (1, 0) and a 2D vector starting at zero and terminating
at (x,y).  
  
**Note:** This function takes account of the cases where x is zero and returns the
correct angle rather than throwing a division by zero exception.  
  
Additional resources: [Tan](Mathf.Tan.md), [Atan](Mathf.Atan.md).

```csharp
using UnityEngine;

public class ExampleClass : MonoBehaviour
{
    public Transform target;
    public float turnSpeed = 2f; // higher = faster slerp

    void Update()
    {
        if (!target) return;

        // Compute desired yaw angle to target in local space
        Vector3 relative = transform.InverseTransformPoint(target.position);
        float angle = Mathf.Atan2(relative.x, relative.z) * Mathf.Rad2Deg;

        // Build target rotation around global up (yaw only)
        Quaternion targetRotation = Quaternion.Euler(0f, transform.eulerAngles.y + angle, 0f);

        // Smoothly rotate toward the target rotation
        transform.rotation = Quaternion.Slerp(
            transform.rotation,
            targetRotation,
            Time.deltaTime * turnSpeed
        );
    }
}
```
