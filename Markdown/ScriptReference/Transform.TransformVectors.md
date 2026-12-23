---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Transform.TransformVectors.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Transform.TransformVectors.html"
source_sha256: e1cff1b767c8fd356e08fe86338c6def15d906ef30d24dde2f14a264a58191be
---

# [Transform](Transform.md).TransformVectors

[Switch to Manual](../Manual/class-Transform.md "Go to Transform Component in the Manual")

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
  
If you need the inverse operation to transform from world space to local space you can use [Transform.InverseTransformVectors](Transform.InverseTransformVectors.md)  
  
Additional resources:[Transform.TransformVector](Transform.TransformVector.md), [Transform.InverseTransformVectors](Transform.InverseTransformVectors.md), [Transform.TransformPoint](Transform.TransformPoint.md), [Transform.TransformDirection](Transform.TransformDirection.md).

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
  
If you need the inverse operation to transform from world space to local space you can use [Transform.InverseTransformVectors](Transform.InverseTransformVectors.md)  
  
Additional resources:[Transform.TransformVector](Transform.TransformVector.md), [Transform.InverseTransformVectors](Transform.InverseTransformVectors.md), [Transform.TransformPoint](Transform.TransformPoint.md), [Transform.TransformDirection](Transform.TransformDirection.md).
