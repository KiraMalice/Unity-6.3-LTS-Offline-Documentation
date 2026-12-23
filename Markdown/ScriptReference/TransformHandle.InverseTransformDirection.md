---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TransformHandle.InverseTransformDirection.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TransformHandle.InverseTransformDirection.html"
source_sha256: 559b5b1340aa4b4543d18bb3b60d8ba89993b8234d55b9ea16758aad5d74e4b4
---

# [TransformHandle](TransformHandle.md).InverseTransformDirection

[Switch to Manual](../Manual/class-TransformHandle.md "Go to TransformHandle Component in the Manual")

## Declaration

```csharp
public Vector3 InverseTransformDirection(Vector3 direction);
```

### Description

Transforms a `direction` from world space to local space. The opposite of [TransformHandle.TransformDirection](TransformHandle.TransformDirection.md).

This operation is not affected by scale or position of the transform. The transformed vector has the same length as the original.  
  
If you need the inverse operation to transform from local space to world space you can use [TransformHandle.TransformDirection](TransformHandle.TransformDirection.md)  
  
You should use [TransformHandle.InverseTransformPoint](TransformHandle.InverseTransformPoint.md) if the vector represents a position in space rather than a direction.  
  
If you need to transform many directions at once consider using [TransformHandle.InverseTransformDirections](TransformHandle.InverseTransformDirections.md) instead as it is much faster than repeatedly calling this function.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        // transform the world forward into local space:
        Vector3 relative;
        relative = transformHandle.InverseTransformDirection(Vector3.forward);
        Debug.Log(relative);
    }
}
```

Additional resources:[TransformHandle.TransformDirection](TransformHandle.TransformDirection.md), [TransformHandle.InverseTransformDirections](TransformHandle.InverseTransformDirections.md), [TransformHandle.InverseTransformPoint](TransformHandle.InverseTransformPoint.md), [TransformHandle.InverseTransformVector](TransformHandle.InverseTransformVector.md).

---

## Declaration

```csharp
public Vector3 InverseTransformDirection(float x,
float y,
float z);
```

### Description

Transforms the direction `x`, `y`, `z` from world space to local space. The opposite of [TransformHandle.TransformDirection](TransformHandle.TransformDirection.md).

This operation is not affected by scale or position of the transform. The transformed vector has the same length as the original.  
  
If you need the inverse operation to transform from local space to world space you can use [TransformHandle.TransformDirection](TransformHandle.TransformDirection.md)  
  
You should use [TransformHandle.InverseTransformPoint](TransformHandle.InverseTransformPoint.md) if the vector represents a position in space rather than a direction.  
  
If you need to transform many directions at once consider using [TransformHandle.InverseTransformDirections](TransformHandle.InverseTransformDirections.md) instead as it is much faster than repeatedly calling this function.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        // transform the world forward into local space:
        Vector3 relative;
        relative = transformHandle.InverseTransformDirection(Vector3.forward);
        Debug.Log(relative);
    }
}
```

Additional resources:[TransformHandle.TransformDirection](TransformHandle.TransformDirection.md), [TransformHandle.InverseTransformDirections](TransformHandle.InverseTransformDirections.md), [TransformHandle.InverseTransformPoint](TransformHandle.InverseTransformPoint.md), [TransformHandle.InverseTransformVector](TransformHandle.InverseTransformVector.md).
