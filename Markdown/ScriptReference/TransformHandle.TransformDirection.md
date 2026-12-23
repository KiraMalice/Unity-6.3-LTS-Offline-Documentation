---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TransformHandle.TransformDirection.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TransformHandle.TransformDirection.html"
source_sha256: 54749a61c76f94b7eac1994169cadf0de222bdbbbe7b007313e0b561e9a60667
---

# [TransformHandle](TransformHandle.md).TransformDirection

[Switch to Manual](../Manual/class-TransformHandle.md "Go to TransformHandle Component in the Manual")

## Declaration

```csharp
public Vector3 TransformDirection(Vector3 direction);
```

### Description

Transforms `direction` from local space to world space.

This operation is not affected by scale or position of the transform. The returned vector has the same length as `direction`.  
  
If you need the inverse operation to transform from world space to local space you can use [TransformHandle.InverseTransformDirection](TransformHandle.InverseTransformDirection.md)  
  
You should use [TransformHandle.TransformPoint](TransformHandle.TransformPoint.md) for the conversion if the vector represents a position rather than a direction.  
  
If you need to transform many directions at once consider using [TransformHandle.TransformDirections](TransformHandle.TransformDirections.md) instead as it is much faster than repeatedly calling this function.  
  
Additional resources: [TransformHandle.TransformDirections](TransformHandle.TransformDirections.md), [TransformHandle.InverseTransformDirection](TransformHandle.InverseTransformDirection.md), [TransformHandle.TransformPoint](TransformHandle.TransformPoint.md), [TransformHandle.TransformVector](TransformHandle.TransformVector.md).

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
  
If you need the inverse operation to transform from world space to local space you can use [TransformHandle.InverseTransformDirection](TransformHandle.InverseTransformDirection.md)  
  
You should use [TransformHandle.TransformPoint](TransformHandle.TransformPoint.md) for the conversion if the vector represents a position rather than a direction.  
  
If you need to transform many directions at once consider using [TransformHandle.TransformDirections](TransformHandle.TransformDirections.md) instead as it is much faster than repeatedly calling this function.  
  
Additional resources: [TransformHandle.TransformDirections](TransformHandle.TransformDirections.md), [TransformHandle.InverseTransformDirection](TransformHandle.InverseTransformDirection.md), [TransformHandle.TransformPoint](TransformHandle.TransformPoint.md), [TransformHandle.TransformVector](TransformHandle.TransformVector.md).
