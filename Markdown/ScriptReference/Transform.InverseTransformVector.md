---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Transform.InverseTransformVector.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Transform.InverseTransformVector.html"
source_sha256: 5e007674764977ceb9270cc3e4c9cec4e41058431aafc2462e78850bb18e779f
---

# [Transform](Transform.md).InverseTransformVector

[Switch to Manual](../Manual/class-Transform.md "Go to Transform Component in the Manual")

## Declaration

```csharp
public Vector3 InverseTransformVector(Vector3 vector);
```

### Parameters

| Parameter | Description |
| --- | --- |
| vector | The vector to transform, in world space. |

### Returns

**Vector3**
The transformed vector, in local space.

### Description

Transforms a `vector` from world space to local space. The opposite of [Transform.TransformVector](Transform.TransformVector.md).

This operation is not affected by position of the transform but it is affected by scale. The returned vector may have a different length than `vector`.  
  
If you need to transform many vectors at once consider using [Transform.InverseTransformVectors](Transform.InverseTransformVectors.md) instead as it is much faster than repeatedly calling this function.  
  
Additional resources:[Transform.TransformVector](Transform.TransformVector.md), [Transform.InverseTransformVectors](Transform.InverseTransformVectors.md), [Transform.InverseTransformPoint](Transform.InverseTransformPoint.md), [Transform.InverseTransformDirection](Transform.InverseTransformDirection.md).

---

## Declaration

```csharp
public Vector3 InverseTransformVector(float x,
float y,
float z);
```

### Parameters

| Parameter | Description |
| --- | --- |
| x | The x component of the vector to transform, in world space. |
| y | The y component of the vector to transform, in world space. |
| z | The z component of the vector to transform, in world space. |

### Returns

**Vector3**
The transformed vector, in local space.

### Description

Transforms the vector `x`, `y`, `z` from world space to local space. The opposite of [Transform.TransformVector](Transform.TransformVector.md).

This operation is not affected by position of the transform but it is affected by scale. The returned vector may have a different length than `vector`.  
  
If you need to transform many vectors at once consider using [Transform.InverseTransformVectors](Transform.InverseTransformVectors.md) instead as it is much faster than repeatedly calling this function.  
  
Additional resources:[Transform.TransformVector](Transform.TransformVector.md), [Transform.InverseTransformVectors](Transform.InverseTransformVectors.md), [Transform.InverseTransformPoint](Transform.InverseTransformPoint.md), [Transform.InverseTransformDirection](Transform.InverseTransformDirection.md).
