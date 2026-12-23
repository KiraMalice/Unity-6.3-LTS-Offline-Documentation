---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TransformHandle.TransformVector.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TransformHandle.TransformVector.html"
source_sha256: 53abc96c27a6c9920c3059864908df1312a88709f174774f7032b4da0580dde9
---

# [TransformHandle](TransformHandle.md).TransformVector

[Switch to Manual](../Manual/class-TransformHandle.md "Go to TransformHandle Component in the Manual")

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
  
If you need the inverse operation to transform from world space to local space you can use [TransformHandle.InverseTransformVector](TransformHandle.InverseTransformVector.md)  
  
If you need to transform many vectors at once consider using [TransformHandle.TransformVectors](TransformHandle.TransformVectors.md) instead as it is much faster than repeatedly calling this function.  
  
Additional resources:[TransformHandle.TransformVectors](TransformHandle.TransformVectors.md), [TransformHandle.InverseTransformVector](TransformHandle.InverseTransformVector.md), [TransformHandle.TransformPoint](TransformHandle.TransformPoint.md), [TransformHandle.TransformDirection](TransformHandle.TransformDirection.md).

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
  
If you need the inverse operation to transform from world space to local space you can use [TransformHandle.InverseTransformVector](TransformHandle.InverseTransformVector.md)  
  
If you need to transform many vectors at once consider using [TransformHandle.TransformVectors](TransformHandle.TransformVectors.md) instead as it is much faster than repeatedly calling this function.  
  
Additional resources:[TransformHandle.TransformVectors](TransformHandle.TransformVectors.md), [TransformHandle.InverseTransformVector](TransformHandle.InverseTransformVector.md), [TransformHandle.TransformPoint](TransformHandle.TransformPoint.md), [TransformHandle.TransformDirection](TransformHandle.TransformDirection.md).
