---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Transform.InverseTransformVectors.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Transform.InverseTransformVectors.html"
source_sha256: ef36efe104b21d1e83c65c114a0819426bf3ca41a22dec5206de6f5b4e0890a1
---

# [Transform](Transform.md).InverseTransformVectors

[Switch to Manual](../Manual/class-Transform.md "Go to Transform Component in the Manual")

### Parameters

| Parameter | Description |
| --- | --- |
| vectors | The vectors to be transformed, each is replaced by the transformed version. |

### Description

Transforms multiple vectors from world space to local space overwriting each original position with the transformed version. The opposite of [Transform.TransformVectors](Transform.TransformVectors.md).

This operation is not affected by position of the transform but it is affected by scale. The transformed vectors may have different lengths than the originals.  
  
Additional resources:[Transform.TransformVectors](Transform.TransformVectors.md), [Transform.InverseTransformVector](Transform.InverseTransformVector.md), [Transform.InverseTransformPoint](Transform.InverseTransformPoint.md), [Transform.InverseTransformDirection](Transform.InverseTransformDirection.md).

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

Transforms the vector `x`, `y`, `z` from world space to local space writing the transformed positions to a possibly different location. The opposite of [Transform.TransformVector](Transform.TransformVector.md).

This operation is not affected by position of the transform but it is affected by scale.The transformed vectors may have different lengths than the originals.  
  
Additional resources:[Transform.TransformVectors](Transform.TransformVectors.md), [Transform.InverseTransformVector](Transform.InverseTransformVector.md), [Transform.InverseTransformPoint](Transform.InverseTransformPoint.md), [Transform.InverseTransformDirection](Transform.InverseTransformDirection.md).
