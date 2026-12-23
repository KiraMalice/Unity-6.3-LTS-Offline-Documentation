---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Vector3.Angle.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Vector3.Angle.html"
source_sha256: bfe8604f5ca49ae3c69da20a80412e2363bf9d3ab7410e07bef58401c3223511
---

# [Vector3](Vector3.md).Angle

## Declaration

```csharp
public static float Angle(Vector3 from,
Vector3 to);
```

### Parameters

| Parameter | Description |
| --- | --- |
| from | The vector from which the angular difference is measured. |
| to | The vector to which the angular difference is measured. |

### Returns

**float**
The angle in degrees between the two vectors.

### Description

Calculates the angle between two vectors.

The angle returned is the angle of rotation from the first vector to the second, when treating these two vector inputs as directions.  
Note: The angle returned will always be between 0 and 180 degrees, because the method returns the smallest angle between the vectors. That is, it will never return a reflex angle.

```csharp
using UnityEngine;

public class AngleExample : MonoBehaviour
{
    public Transform target;

    // prints "close" if the z-axis of this transform looks
    // almost towards the target

    void Update()
    {
        Vector3 targetDir = target.position - transform.position;
        float angle = Vector3.Angle(targetDir, transform.forward);

        if (angle < 5.0f)
            print("Close");
    }
}
```

Additional resources: [SignedAngle](Vector3.SignedAngle.md) function.
