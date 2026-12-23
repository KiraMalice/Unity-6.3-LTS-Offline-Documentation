---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TransformHandle.InverseTransformVector.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TransformHandle.InverseTransformVector.html"
source_sha256: bfbf1edc4b8e1acbcf7740db4b3b30a4d6f026c47084d7d0c5e07ab6330d9783
---

# [TransformHandle](TransformHandle.md).InverseTransformVector

[Switch to Manual](../Manual/class-TransformHandle.md "Go to TransformHandle Component in the Manual")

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

Transforms a `vector` from world space to local space. The opposite of [TransformHandle.TransformVector](TransformHandle.TransformVector.md).

This operation is not affected by position of the transform but it is affected by scale. The returned vector may have a different length than `vector`.  
  
If you need to transform many vectors at once consider using [TransformHandle.InverseTransformVectors](TransformHandle.InverseTransformVectors.md) instead as it is much faster than repeatedly calling this function.  
  
Additional resources:[TransformHandle.TransformVector](TransformHandle.TransformVector.md), [TransformHandle.InverseTransformVectors](TransformHandle.InverseTransformVectors.md), [TransformHandle.InverseTransformPoint](TransformHandle.InverseTransformPoint.md), [TransformHandle.InverseTransformDirection](TransformHandle.InverseTransformDirection.md).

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

Transforms the vector `x`, `y`, `z` from world space to local space. The opposite of [TransformHandle.TransformVector](TransformHandle.TransformVector.md).

This operation is not affected by position of the transform but it is affected by scale. The returned vector may have a different length than `vector`.  
  
If you need to transform many vectors at once consider using [TransformHandle.InverseTransformVectors](TransformHandle.InverseTransformVectors.md) instead as it is much faster than repeatedly calling this function.  
  
Additional resources:[TransformHandle.TransformVector](TransformHandle.TransformVector.md), [TransformHandle.InverseTransformVectors](TransformHandle.InverseTransformVectors.md), [TransformHandle.InverseTransformPoint](TransformHandle.InverseTransformPoint.md), [TransformHandle.InverseTransformDirection](TransformHandle.InverseTransformDirection.md).
