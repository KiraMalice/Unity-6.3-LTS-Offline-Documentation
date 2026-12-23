---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Quaternion-operator_multiply.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Quaternion-operator_multiply.html"
source_sha256: 67d0d67856baaee81b093686abea4d98964d385cc250fb329943c524348a422b
---

# [Quaternion](Quaternion.md).operator \*

[Switch to Manual](../Manual/class-Quaternion.md "Go to Quaternion Component in the Manual")

## Declaration

```csharp
public static Quaternion operator *(Quaternion lhs,
Quaternion rhs);
```

### Parameters

| Parameter | Description |
| --- | --- |
| lhs | Left-hand side quaternion. |
| rhs | Right-hand side quaternion. |

### Description

Combines rotations `lhs` and `rhs`.

Rotating by the product `lhs` \* `rhs` is the same as applying the two rotations in sequence: `rhs` first and then `lhs`, relative to the original reference frame. Note that this means rotations are not commutative, so `lhs` \* `rhs` does not give the same rotation as `rhs` \* `lhs`.

```csharp
using UnityEngine;

public class QuaternionProduct : MonoBehaviour
{
    void Start()
    {
        // Two simple rotations
        Quaternion rotX = Quaternion.AngleAxis(90, Vector3.right);
        Quaternion rotY = Quaternion.AngleAxis(90, Vector3.up);
        
        // Order matters: lhs * rhs does not equal rhs * lhs
        Quaternion result1 = rotX * rotY;  // applies Y rotation first, then X
        Quaternion result2 = rotY * rotX;  // applies X rotation first, then Y
        
        Debug.Log($"X * Y = {result1.eulerAngles}");
        Debug.Log($"Y * X = {result2.eulerAngles}");
        
        // Apply one result to see the difference
        transform.rotation = result1;
    }
}
```

---

## Declaration

```csharp
public static Vector3 operator *(Quaternion rotation,
Vector3 point);
```

### Parameters

| Parameter | Description |
| --- | --- |
| rotation | Quaternion reprensenting rotation to apply. |
| point | Vector3 to rotate. |

### Description

Transform the Vector3 `point` using `rotation` quaternion.

```csharp
using UnityEngine;
using System.Collections;

public class Example2 : MonoBehaviour
{
    private void Start()
    {
        //Creates an array of three points forming a triangle
        Vector3[] points = new Vector3[]
        {
            new Vector3(-1, -1, 0),
            new Vector3(1, -1, 0),
            new Vector3(0, 1, 0)
        };

        //Creates a Quaternion rotation of 5 degrees around the Z axis
        Quaternion rotation = Quaternion.AngleAxis(5, Vector3.forward);

        //Loop through the array of Vector3s and apply the rotation
        for (int n = 0; n < points.Length; n++)
        {
            Vector3 rotatedPoint = rotation * points[n];
            //Output the new rotation values
            Debug.Log("Point " + n + " rotated: " + rotatedPoint);
        }
    }
}
```
