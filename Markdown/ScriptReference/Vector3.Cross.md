---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Vector3.Cross.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Vector3.Cross.html"
source_sha256: be5d280713b3fa3bf245a979f1926a974a1178a08717e66c956e5b1bba9b9477
---

# [Vector3](Vector3.md).Cross

## Declaration

```csharp
public static Vector3 Cross(Vector3 lhs,
Vector3 rhs);
```

### Parameters

| Parameter | Description |
| --- | --- |
| lhs | The first input vector. |
| rhs | The second input vector. |

### Returns

**Vector3**
The cross product of the `lhs` and `rhs` vectors. This vector is usually not normalized.

### Description

Calculates the cross product of two three-dimensional vectors.

The cross product of two three-dimensional vectors results in a third vector which is
perpendicular to the two input vectors. The result's magnitude is equal to the magnitudes of the
two inputs multiplied together and then multiplied by the sine of the angle between
the inputs. You can determine the direction of the result vector from the two input
vectors using the "left hand rule".  
  
![](../../StaticFiles/ScriptRefImages/LeftHandRuleDiagram.png)  
*The left hand rule applied to Cross(a, b).*

```csharp
using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    // Get the normal to a triangle from the three corner points a, b, and o, where o is the common origin point used to calculate two side vectors of the triangle.
    Vector3 GetNormal(Vector3 a, Vector3 b, Vector3 o)
    {
        // Calculate vectors corresponding to two of the sides of the triangle.
        Vector3 side1 = a - o;
        Vector3 side2 = b - o;

        // Cross the vectors to get a perpendicular vector, then normalize it. This is the Result vector in the drawing above.
        return Vector3.Cross(side1, side2).normalized;
    }
}
```
