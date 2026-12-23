---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TransformHandle.InverseTransformPoints.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TransformHandle.InverseTransformPoints.html"
source_sha256: 98ae8155f65a8f90350fcbee759c7ead6c9684e5ffb2c2c026eab9aa80e259cb
---

# [TransformHandle](TransformHandle.md).InverseTransformPoints

[Switch to Manual](../Manual/class-TransformHandle.md "Go to TransformHandle Component in the Manual")

## Declaration

```csharp
public void InverseTransformPoints(Span<Vector3> positions);
```

### Parameters

| Parameter | Description |
| --- | --- |
| positions | The positions of the points to be transformed, each is replaced by the transformed version. |

### Description

Transforms multiple positions from world space to local space overwriting each original position with the transformed version.

This function is essentially the opposite of [TransformHandle.TransformPoints](TransformHandle.TransformPoints.md) which is used to convert from local to world space.  
  
Note that the returned positions are affected by scale. Use [Transform.InverseTransformDirections](Transform.InverseTransformDirections.md) if you are dealing with direction vectors rather than positions.  
  
Additional resources:[TransformHandle.TransformPoints](TransformHandle.TransformPoints.md), [TransformHandle.InverseTransformPoint](TransformHandle.InverseTransformPoint.md), [TransformHandle.InverseTransformDirections](TransformHandle.InverseTransformDirections.md), [TransformHandle.InverseTransformVectors](TransformHandle.InverseTransformVectors.md).

---

## Declaration

```csharp
public void InverseTransformPoints(ReadOnlySpan<Vector3> positions,
Span<Vector3> transformedPositions);
```

### Parameters

| Parameter | Description |
| --- | --- |
| positions | The positions of the points to be transformed, these vectors are not modified by the function unless the `transformedPositions` span overlaps. |
| transformedPositions | Receives the transformed positions of each point, must be the same length as the `positions` span otherwise an exception will be thrown. If this span overlaps the `positions` span other than representing the exact same elements the behaviour is undefined. |

### Description

Transforms multiple positions from world space to local space writing the transformed positions to a possibly different location.

This function is essentially the opposite of [TransformHandle.TransformPoints](TransformHandle.TransformPoints.md) which is used to convert from local to world space.  
  
Note that the returned positions are affected by scale. Use [TransformHandle.InverseTransformDirections](TransformHandle.InverseTransformDirections.md) if you are dealing with direction vectors rather than positions.  
  
Additional resources:[TransformHandle.TransformPoints](TransformHandle.TransformPoints.md), [TransformHandle.InverseTransformPoint](TransformHandle.InverseTransformPoint.md), [TransformHandle.InverseTransformDirections](TransformHandle.InverseTransformDirections.md), [TransformHandle.InverseTransformVectors](TransformHandle.InverseTransformVectors.md).
