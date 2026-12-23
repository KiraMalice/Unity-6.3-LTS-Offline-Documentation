---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Transform.InverseTransformDirection.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Transform.InverseTransformDirection.html"
source_sha256: 01900f148e0e4687d5ea4a1a03a0eb4d1b8dee9d65564f60b6e1d227fe259c57
---

# [Transform](Transform.md).InverseTransformDirection

[Switch to Manual](../Manual/class-Transform.md "Go to Transform Component in the Manual")

## Declaration

```csharp
public Vector3 InverseTransformDirection(Vector3 direction);
```

### Description

Transforms a `direction` from world space to local space. The opposite of [Transform.TransformDirection](Transform.TransformDirection.md).

This operation is not affected by scale or position of the transform. The transformed vector has the same length as the original.  
  
If you need the inverse operation to transform from local space to world space you can use [Transform.TransformDirection](Transform.TransformDirection.md)  
  
You should use [Transform.InverseTransformPoint](Transform.InverseTransformPoint.md) if the vector represents a position in space rather than a direction.  
  
If you need to transform many directions at once consider using [Transform.InverseTransformDirections](Transform.InverseTransformDirections.md) instead as it is much faster than repeatedly calling this function.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        // transform the world forward into local space:
        Vector3 relative;
        relative = transform.InverseTransformDirection(Vector3.forward);
        Debug.Log(relative);
    }
}
```

Additional resources:[Transform.TransformDirection](Transform.TransformDirection.md), [Transform.InverseTransformDirections](Transform.InverseTransformDirections.md), [Transform.InverseTransformPoint](Transform.InverseTransformPoint.md), [Transform.InverseTransformVector](Transform.InverseTransformVector.md).

---

## Declaration

```csharp
public Vector3 InverseTransformDirection(float x,
float y,
float z);
```

### Description

Transforms the direction `x`, `y`, `z` from world space to local space. The opposite of [Transform.TransformDirection](Transform.TransformDirection.md).

This operation is not affected by scale or position of the transform. The transformed vector has the same length as the original.  
  
If you need the inverse operation to transform from local space to world space you can use [Transform.TransformDirection](Transform.TransformDirection.md)  
  
You should use [Transform.InverseTransformPoint](Transform.InverseTransformPoint.md) if the vector represents a position in space rather than a direction.  
  
If you need to transform many directions at once consider using [Transform.InverseTransformDirections](Transform.InverseTransformDirections.md) instead as it is much faster than repeatedly calling this function.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        // transform the world forward into local space:
        Vector3 relative;
        relative = transform.InverseTransformDirection(Vector3.forward);
        Debug.Log(relative);
    }
}
```

Additional resources:[Transform.TransformDirection](Transform.TransformDirection.md), [Transform.InverseTransformDirections](Transform.InverseTransformDirections.md), [Transform.InverseTransformPoint](Transform.InverseTransformPoint.md), [Transform.InverseTransformVector](Transform.InverseTransformVector.md).
