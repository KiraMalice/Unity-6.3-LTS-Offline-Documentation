---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TransformHandle.TransformVectors.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TransformHandle.TransformVectors.html"
source_sha256: ce635cba6162945bef327afcfcdd982ca3b1d4e9604be656dc3a3ba52431e9b4
---

# [TransformHandle](TransformHandle.md).TransformVectors

[Switch to Manual](../Manual/class-TransformHandle.md "Go to TransformHandle Component in the Manual")

## Declaration

```csharp
public void TransformVectors(Span<Vector3> vectors);
```

### Parameters

| Parameter | Description |
| --- | --- |
| vectors | The vectors to be transformed, each is replaced by the transformed version. |

### Description

Transforms multiple vectors from local space to world space overwriting each original vector with the transformed version.

This operation is not affected by the position of the transform, but it is affected by scale. The transformed vectors may have a different length to the original versions.  
  
If you need the inverse operation to transform from world space to local space you can use [TransformHandle.InverseTransformVectors](TransformHandle.InverseTransformVectors.md)  
  
Additional resources:[TransformHandle.TransformVector](TransformHandle.TransformVector.md), [TransformHandle.InverseTransformVectors](TransformHandle.InverseTransformVectors.md), [TransformHandle.TransformPoint](TransformHandle.TransformPoint.md), [TransformHandle.TransformDirection](TransformHandle.TransformDirection.md).

---

## Declaration

```csharp
public void TransformVectors(ReadOnlySpan<Vector3> vectors,
Span<Vector3> transformedVectors);
```

### Parameters

| Parameter | Description |
| --- | --- |
| vectors | The vectors to be transformed, these vectors are not modified by the function unless the `transformedVectors` span overlaps. |
| transformedVectors | Receives the transformed vectors, must be the same length as `vectors` otherwise an exception will be thrown. If this span overlaps `vectors` other than representing the exact same elements the behaviour is undefined. |

### Description

Transforms multiple vectors from local space to world space writing the transformed versions to a possibly different location.

This operation is not affected by the position of the transform, but is is affected by scale.The transformed vectors may have a different length to the original versions.  
  
If you need the inverse operation to transform from world space to local space you can use [TransformHandle.InverseTransformVectors](TransformHandle.InverseTransformVectors.md)  
  
Additional resources:[TransformHandle.TransformVector](TransformHandle.TransformVector.md), [TransformHandle.InverseTransformVectors](TransformHandle.InverseTransformVectors.md), [TransformHandle.TransformPoint](TransformHandle.TransformPoint.md), [TransformHandle.TransformDirection](TransformHandle.TransformDirection.md).
