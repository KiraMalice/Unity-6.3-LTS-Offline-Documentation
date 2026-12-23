---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Transform.TransformVector.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Transform.TransformVector.html"
source_sha256: d5bde69fe36d8240cabb4c23db18c6bb0f2bef2967630b84be2cafbb1f5a7c29
---

# [Transform](Transform.md).TransformVector

[Switch to Manual](../Manual/class-Transform.md "Go to Transform Component in the Manual")

## Declaration

```csharp
public Vector3 TransformVector(Vector3 vector);
```

### Parameters

| Parameter | Description |
| --- | --- |
| vector | The vector to transform, in local space. |

### Returns

**Vector3**
The transformed vector, in world space.

### Description

Transforms `vector` from local space to world space.

This operation is not affected by position of the transform, but it is affected by scale.
The returned vector may have a different length than `vector`.  
  
If you need the inverse operation to transform from world space to local space you can use [Transform.InverseTransformVector](Transform.InverseTransformVector.md)  
  
If you need to transform many vectors at once consider using [Transform.TransformVectors](Transform.TransformVectors.md) instead as it is much faster than repeatedly calling this function.  
  
Additional resources:[Transform.TransformVectors](Transform.TransformVectors.md), [Transform.InverseTransformVector](Transform.InverseTransformVector.md), [Transform.TransformPoint](Transform.TransformPoint.md), [Transform.TransformDirection](Transform.TransformDirection.md).

---

## Declaration

```csharp
public Vector3 TransformVector(float x,
float y,
float z);
```

### Parameters

| Parameter | Description |
| --- | --- |
| x | The x component of the vector to transform, in local space. |
| y | The y component of the vector to transform, in local space. |
| z | The z component of the vector to transform, in local space. |

### Returns

**Vector3**
The transformed vector, in world space.

### Description

Transforms vector `x`, `y`, `z` from local space to world space.

This operation is not affected by position of the transform, but is is affected by scale.
The returned vector may have a different length than `vector`.  
  
If you need the inverse operation to transform from world space to local space you can use [Transform.InverseTransformVector](Transform.InverseTransformVector.md)  
  
If you need to transform many vectors at once consider using [Transform.TransformVectors](Transform.TransformVectors.md) instead as it is much faster than repeatedly calling this function.  
  
Additional resources:[Transform.TransformVectors](Transform.TransformVectors.md), [Transform.InverseTransformVector](Transform.InverseTransformVector.md), [Transform.TransformPoint](Transform.TransformPoint.md), [Transform.TransformDirection](Transform.TransformDirection.md).
