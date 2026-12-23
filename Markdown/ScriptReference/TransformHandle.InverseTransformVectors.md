---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TransformHandle.InverseTransformVectors.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TransformHandle.InverseTransformVectors.html"
source_sha256: cdfb65659b817a392ddfe2e39809132389b5c7e63ea8ca3712a1a36795f1dc87
---

# [TransformHandle](TransformHandle.md).InverseTransformVectors

[Switch to Manual](../Manual/class-TransformHandle.md "Go to TransformHandle Component in the Manual")

## Declaration

```csharp
public void InverseTransformVectors(Span<Vector3> vectors);
```

### Parameters

| Parameter | Description |
| --- | --- |
| vectors | The vectors to be transformed, each is replaced by the transformed version. |

### Description

Transforms multiple vectors from world space to local space overwriting each original position with the transformed version. The opposite of [TransformHandle.TransformVectors](TransformHandle.TransformVectors.md).

This operation is not affected by position of the transform but it is affected by scale. The transformed vectors may have different lengths than the originals.  
  
Additional resources:[TransformHandle.TransformVectors](TransformHandle.TransformVectors.md), [TransformHandle.InverseTransformVector](TransformHandle.InverseTransformVector.md), [TransformHandle.InverseTransformPoint](TransformHandle.InverseTransformPoint.md), [TransformHandle.InverseTransformDirection](TransformHandle.InverseTransformDirection.md).

---

## Declaration

```csharp
public void InverseTransformVectors(ReadOnlySpan<Vector3> vectors,
Span<Vector3> transformedVectors);
```

### Parameters

| Parameter | Description |
| --- | --- |
| vectors | The vectors to be transformed, these vectors are not modified by the function unless the `transformedVectors` span overlaps. |
| transformedVectors | Receives the transformed vectors, must be the same length as `vectors` otherwise an exception will be thrown. If this span overlaps `vectors` other than representing the exact same elements the behaviour is undefined. |

### Description

Transforms the vector `x`, `y`, `z` from world space to local space writing the transformed positions to a possibly different location. The opposite of [TransformHandle.TransformVector](TransformHandle.TransformVector.md).

This operation is not affected by position of the transform but it is affected by scale.The transformed vectors may have different lengths than the originals.  
  
Additional resources:[TransformHandle.TransformVectors](TransformHandle.TransformVectors.md), [TransformHandle.InverseTransformVector](TransformHandle.InverseTransformVector.md), [TransformHandle.InverseTransformPoint](TransformHandle.InverseTransformPoint.md), [TransformHandle.InverseTransformDirection](TransformHandle.InverseTransformDirection.md).
