---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Transform.TransformDirection.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Transform.TransformDirection.html"
source_sha256: 49661e19e880b1c0e6fc913333097dc024091101c67916eda62c675e71273006
---

# [Transform](Transform.md).TransformDirection

[Switch to Manual](../Manual/class-Transform.md "Go to Transform Component in the Manual")

## Declaration

```csharp
public Vector3 TransformDirection(Vector3 direction);
```

### Description

Transforms `direction` from local space to world space.

This operation is not affected by scale or position of the transform. The returned vector has the same length as `direction`.  
  
If you need the inverse operation to transform from world space to local space you can use [Transform.InverseTransformDirection](Transform.InverseTransformDirection.md)  
  
You should use [Transform.TransformPoint](Transform.TransformPoint.md) for the conversion if the vector represents a position rather than a direction.  
  
If you need to transform many directions at once consider using [Transform.TransformDirections](Transform.TransformDirections.md) instead as it is much faster than repeatedly calling this function.  
  
Additional resources: [Transform.TransformDirections](Transform.TransformDirections.md), [Transform.InverseTransformDirection](Transform.InverseTransformDirection.md), [Transform.TransformPoint](Transform.TransformPoint.md), [Transform.TransformVector](Transform.TransformVector.md).

---

## Declaration

```csharp
public Vector3 TransformDirection(float x,
float y,
float z);
```

### Description

Transforms direction `x`, `y`, `z` from local space to world space.

This operation is not affected by scale or position of the transform. The returned vector has the same length as `direction`.  
  
If you need the inverse operation to transform from world space to local space you can use [Transform.InverseTransformDirection](Transform.InverseTransformDirection.md)  
  
You should use [Transform.TransformPoint](Transform.TransformPoint.md) for the conversion if the vector represents a position rather than a direction.  
  
If you need to transform many directions at once consider using [Transform.TransformDirections](Transform.TransformDirections.md) instead as it is much faster than repeatedly calling this function.  
  
Additional resources: [Transform.TransformDirections](Transform.TransformDirections.md), [Transform.InverseTransformDirection](Transform.InverseTransformDirection.md), [Transform.TransformPoint](Transform.TransformPoint.md), [Transform.TransformVector](Transform.TransformVector.md).
