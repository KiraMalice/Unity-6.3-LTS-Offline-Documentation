---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Transform.InverseTransformDirections.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Transform.InverseTransformDirections.html"
source_sha256: 9f12901d4485b26804ee1c2b17522b83fc5bd82428fa2b65b45e76ec8d626009
---

# [Transform](Transform.md).InverseTransformDirections

[Switch to Manual](../Manual/class-Transform.md "Go to Transform Component in the Manual")

## Declaration

```csharp
public void InverseTransformDirections(Span<Vector3> directions);
```

### Parameters

| Parameter | Description |
| --- | --- |
| directions | The directions to be transformed, each is replaced by the transformed version. |

### Description

Transforms multiple directions from world space to local space overwriting each original position with the transformed version. The opposite of [Transform.TransformDirections](Transform.TransformDirections.md).

This operation is not affected by scale or position of the transform. The transformed vectors have the same lengths as the originals.  
  
If you need the inverse operation to transform from local space to world space you can use [Transform.TransformDirections](Transform.TransformDirections.md)  
  
You should use [Transform.InverseTransformPoints](Transform.InverseTransformPoints.md) if the vectors represent positions in space rather than directions.  
  
Additional resources:[Transform.InverseTransformDirection](Transform.InverseTransformDirection.md), [Transform.TransformDirections](Transform.TransformDirections.md), [Transform.InverseTransformPoints](Transform.InverseTransformPoints.md), [Transform.InverseTransformVectors](Transform.InverseTransformVectors.md).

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

Transforms multiple directions from world space to local space writing the transformed positions to a possibly different location. The opposite of [Transform.TransformDirections](Transform.TransformDirections.md).

This operation is not affected by scale or position of the transform. The transformed vectors have the same lengths as the originals.  
  
If you need the inverse operation to transform from local space to world space you can use [Transform.TransformDirections](Transform.TransformDirections.md)  
  
You should use [Transform.InverseTransformPoints](Transform.InverseTransformPoints.md) if the vectors represent positions in space rather than directions.  
  
Additional resources:[Transform.InverseTransformDirection](Transform.InverseTransformDirection.md), [Transform.TransformDirections](Transform.TransformDirections.md), [Transform.InverseTransformPoints](Transform.InverseTransformPoints.md), [Transform.InverseTransformVectors](Transform.InverseTransformVectors.md).
