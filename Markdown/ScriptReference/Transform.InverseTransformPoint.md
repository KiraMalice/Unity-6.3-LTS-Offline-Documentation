---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Transform.InverseTransformPoint.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Transform.InverseTransformPoint.html"
source_sha256: 84792d60ecf9a212e0b963271aa140ed0dd21efa623c6c58fef0336a4020cfde
---

# [Transform](Transform.md).InverseTransformPoint

[Switch to Manual](../Manual/class-Transform.md "Go to Transform Component in the Manual")

## Declaration

```csharp
public Vector3 InverseTransformPoint(Vector3 position);
```

### Description

Transforms `position` from world space to local space.

This function is essentially the opposite of [Transform.TransformPoint](Transform.TransformPoint.md) which is used to convert from local to world space.  
  
Note that the returned position is affected by scale. Use [Transform.InverseTransformDirection](Transform.InverseTransformDirection.md) if you are dealing with direction vectors rather than positions.  
  
If you need to transform many points at once consider using [Transform.InverseTransformPoints](Transform.InverseTransformPoints.md) instead as it is much faster than repeatedly calling this function.

```csharp
// Calculate the transform's position relative to the camera.
using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    public Transform cam;
    public Vector3 cameraRelative;

    void Start()
    {
        cam = Camera.main.transform;
        Vector3 cameraRelative = cam.InverseTransformPoint(transform.position);

        if (cameraRelative.z > 0)
            print("The object is in front of the camera");
        else
            print("The object is behind the camera");
    }
}
```

Additional resources:[Transform.TransformPoint](Transform.TransformPoint.md), [Transform.InverseTransformPoints](Transform.InverseTransformPoints.md), [Transform.InverseTransformDirection](Transform.InverseTransformDirection.md), [Transform.InverseTransformVector](Transform.InverseTransformVector.md).

---

## Declaration

```csharp
public Vector3 InverseTransformPoint(float x,
float y,
float z);
```

### Description

Transforms the position `x`, `y`, `z` from world space to local space.

This function is essentially the opposite of [Transform.TransformPoint](Transform.TransformPoint.md) which is used to convert from local to world space.  
  
Note that the returned position is affected by scale. Use [Transform.InverseTransformDirection](Transform.InverseTransformDirection.md) if you are dealing with direction vectors rather than positions.  
  
If you need to transform many points at once consider using [Transform.InverseTransformPoints](Transform.InverseTransformPoints.md) instead as it is much faster than repeatedly calling this function.

```csharp
// Calculate the world origin relative to this transform.
using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    void Start()
    {
        Vector3 relativePoint = transform.InverseTransformPoint(0, 0, 0);

        if (relativePoint.z > 0)
            print("The world origin is in front of this object");
        else
            print("The world origin is behind this object");
    }
}
```

Additional resources:[Transform.TransformPoint](Transform.TransformPoint.md), [Transform.InverseTransformPoints](Transform.InverseTransformPoints.md), [Transform.InverseTransformDirection](Transform.InverseTransformDirection.md), [Transform.InverseTransformVector](Transform.InverseTransformVector.md).
