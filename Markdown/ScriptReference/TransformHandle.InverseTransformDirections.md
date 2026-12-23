---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TransformHandle.InverseTransformDirections.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TransformHandle.InverseTransformDirections.html"
source_sha256: ee46fae4a4c9516150edf2dc3bdc745ace01bd78f27bffc34fb7d5169dc9ea6c
---

# [TransformHandle](TransformHandle.md).InverseTransformDirections

[Switch to Manual](../Manual/class-TransformHandle.md "Go to TransformHandle Component in the Manual")

## Declaration

```csharp
public void InverseTransformDirections(Span<Vector3> directions);
```

### Parameters

| Parameter | Description |
| --- | --- |
| directions | The directions to be transformed, each is replaced by the transformed version. |

### Description

Transforms multiple directions from world space to local space overwriting each original position with the transformed version. The opposite of [TransformHandle.TransformDirections](TransformHandle.TransformDirections.md).

This operation is not affected by scale or position of the transform. The transformed vectors have the same lengths as the originals.  
  
If you need the inverse operation to transform from local space to world space you can use [TransformHandle.TransformDirections](TransformHandle.TransformDirections.md)  
  
You should use [TransformHandle.InverseTransformPoints](TransformHandle.InverseTransformPoints.md) if the vectors represent positions in space rather than directions.  
  
Additional resources:[TransformHandle.InverseTransformDirection](TransformHandle.InverseTransformDirection.md), [TransformHandle.TransformDirections](TransformHandle.TransformDirections.md), [TransformHandle.InverseTransformPoints](TransformHandle.InverseTransformPoints.md), [TransformHandle.InverseTransformVectors](TransformHandle.InverseTransformVectors.md).

---

## Declaration

```csharp
public void InverseTransformDirections(ReadOnlySpan<Vector3> directions,
Span<Vector3> transformedDirections);
```

### Parameters

| Parameter | Description |
| --- | --- |
| directions | The directions to be transformed, these vectors are not modified by the function unless the `transformedDirections` span overlaps. |
| transformedDirections | Receives the transformed directions, must be the same length as the `directions` span otherwise an exception will be thrown. If this span overlaps `directions` other than representing the exact same elements the behaviour is undefined. |

### Description

Transforms multiple directions from world space to local space writing the transformed positions to a possibly different location. The opposite of [TransformHandle.TransformDirections](TransformHandle.TransformDirections.md).

This operation is not affected by scale or position of the transform. The transformed vectors have the same lengths as the originals.  
  
If you need the inverse operation to transform from local space to world space you can use [TransformHandle.TransformDirections](TransformHandle.TransformDirections.md)  
  
You should use [TransformHandle.InverseTransformPoints](TransformHandle.InverseTransformPoints.md) if the vectors represent positions in space rather than directions.  
  
Additional resources:[TransformHandle.InverseTransformDirection](TransformHandle.InverseTransformDirection.md), [TransformHandle.TransformDirections](TransformHandle.TransformDirections.md), [TransformHandle.InverseTransformPoints](TransformHandle.InverseTransformPoints.md), [TransformHandle.InverseTransformVectors](TransformHandle.InverseTransformVectors.md).
