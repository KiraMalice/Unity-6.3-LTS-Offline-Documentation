---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TransformHandle.TransformDirections.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TransformHandle.TransformDirections.html"
source_sha256: 530d452c8b6759baefbd3ec52f9b620d1557b56a708cebc825c1064bf8c36655
---

# [TransformHandle](TransformHandle.md).TransformDirections

[Switch to Manual](../Manual/class-TransformHandle.md "Go to TransformHandle Component in the Manual")

## Declaration

```csharp
public void TransformDirections(Span<Vector3> directions);
```

### Parameters

| Parameter | Description |
| --- | --- |
| directions | The directions to be transformed, each is replaced by the transformed version. |

### Description

Transforms multiple directions from local space to world space overwriting each original direction with the transformed version.

This operation is not affected by scale or position of the transform. The transformed vectors have the same length as the original versions.  
  
If you need the inverse operation to transform from world space to local space you can use [TransformHandle.InverseTransformDirections](TransformHandle.InverseTransformDirections.md)  
  
You should use [TransformHandle.TransformPoints](TransformHandle.TransformPoints.md) for the conversion if the vectors represent positions rather than directions.  
  
Additional resources: [TransformHandle.TransformDirection](TransformHandle.TransformDirection.md), [TransformHandle.InverseTransformDirections](TransformHandle.InverseTransformDirections.md), [TransformHandle.TransformPoints](TransformHandle.TransformPoints.md), [TransformHandle.TransformVectors](TransformHandle.TransformVectors.md).

---

## Declaration

```csharp
public void TransformDirections(ReadOnlySpan<Vector3> directions,
Span<Vector3> transformedDirections);
```

### Parameters

| Parameter | Description |
| --- | --- |
| directions | The directions to be transformed, these vectors are not modified by the function unless the `transformedDirections` span overlaps. |
| transformedDirections | Receives the transformed directions, must be the same length as `directions` otherwise an exception will be thrown. If this span overlaps `directions` other than representing the exact same elements the behaviour is undefined. |

### Description

Transforms multiple directions from local space to world space writing the transformed directions to a possibly different location.

This operation is not affected by scale or position of the transform. The transformed vectors have the same length as the original versions.  
  
If you need the inverse operation to transform from world space to local space you can use [TransformHandle.InverseTransformDirections](TransformHandle.InverseTransformDirections.md)  
  
You should use [TransformHandle.TransformPoints](TransformHandle.TransformPoints.md) for the conversion if the vectors represent positions rather than directions.  
  
Additional resources: [TransformHandle.TransformDirection](TransformHandle.TransformDirection.md), [TransformHandle.InverseTransformDirections](TransformHandle.InverseTransformDirections.md), [TransformHandle.TransformPoints](TransformHandle.TransformPoints.md), [TransformHandle.TransformVectors](TransformHandle.TransformVectors.md).
