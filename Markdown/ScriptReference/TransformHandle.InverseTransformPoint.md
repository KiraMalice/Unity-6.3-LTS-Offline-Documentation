---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TransformHandle.InverseTransformPoint.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TransformHandle.InverseTransformPoint.html"
source_sha256: b71625b4cf7dd05e23c8f1973b2354def1edbb3bb77c1c2eed4e6a72e1d99354
---

# [TransformHandle](TransformHandle.md).InverseTransformPoint

[Switch to Manual](../Manual/class-TransformHandle.md "Go to TransformHandle Component in the Manual")

## Declaration

```csharp
public Vector3 InverseTransformPoint(Vector3 point);
```

### Description

Transforms `position` from world space to local space.

This function is essentially the opposite of [TransformHandle.TransformPoint](TransformHandle.TransformPoint.md) which is used to convert from local to world space.  
  
Note that the returned position is affected by scale. Use [TransformHandle.InverseTransformDirection](TransformHandle.InverseTransformDirection.md) if you are dealing with direction vectors rather than positions.  
  
If you need to transform many points at once consider using [TransformHandle.InverseTransformPoints](TransformHandle.InverseTransformPoints.md) instead as it is much faster than repeatedly calling this function.

```csharp
// Calculate the transform's position relative to the camera.
using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    public TransformHandle cam;
    public Vector3 cameraRelative;

    void Start()
    {
        cam = Camera.main.transformHandle;
        Vector3 cameraRelative = cam.InverseTransformPoint(transformHandle.position);

        if (cameraRelative.z > 0)
            print("The object is in front of the camera");
        else
            print("The object is behind the camera");
    }
}
```

Additional resources:[TransformHandle.TransformPoint](TransformHandle.TransformPoint.md), [TransformHandle.InverseTransformPoints](TransformHandle.InverseTransformPoints.md), [TransformHandle.InverseTransformDirection](TransformHandle.InverseTransformDirection.md), [TransformHandle.InverseTransformVector](TransformHandle.InverseTransformVector.md).

---

## Declaration

```csharp
public Vector3 InverseTransformPoint(float x,
float y,
float z);
```

### Description

Transforms the position `x`, `y`, `z` from world space to local space.

This function is essentially the opposite of [TransformHandle.TransformPoint](TransformHandle.TransformPoint.md) which is used to convert from local to world space.  
  
Note that the returned position is affected by scale. Use [TransformHandle.InverseTransformDirection](TransformHandle.InverseTransformDirection.md) if you are dealing with direction vectors rather than positions.  
  
If you need to transform many points at once consider using [TransformHandle.InverseTransformPoints](TransformHandle.InverseTransformPoints.md) instead as it is much faster than repeatedly calling this function.

```csharp
// Calculate the world origin relative to this transform.
using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    void Start()
    {
        Vector3 relativePoint = transformHandle.InverseTransformPoint(0, 0, 0);

        if (relativePoint.z > 0)
            print("The world origin is in front of this object");
        else
            print("The world origin is behind this object");
    }
}
```

Additional resources:[TransformHandle.TransformPoint](TransformHandle.TransformPoint.md), TransTransformHandleform.InverseTransformPoints, [TransformHandle.InverseTransformDirection](TransformHandle.InverseTransformDirection.md), [TransformHandle.InverseTransformVector](TransformHandle.InverseTransformVector.md).
