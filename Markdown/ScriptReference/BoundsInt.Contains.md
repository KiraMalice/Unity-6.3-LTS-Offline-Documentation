---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/BoundsInt.Contains.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/BoundsInt.Contains.html"
source_sha256: b8f480995952e80ca5df85bca0c0f88a72e9843c51e7d1a58d1330f9e17dd527
---

# [BoundsInt](BoundsInt.md).Contains

## Declaration

```csharp
public bool Contains(Vector3Int position);
```

## Declaration

```csharp

```

### Parameters

| Parameter | Description |
| --- | --- |
| position | Point to check. |

### Returns

**bool**
Is `point` contained in the bounding box?

### Description

Is `point` contained in the bounding box?

A point is contained in the bounding box if its x, y and z components are greater or equal to [BoundsInt.xMin](BoundsInt-xMin.md), [BoundsInt.yMin](BoundsInt-yMin.md) and [BoundsInt.zMin](BoundsInt-zMin.md) respectively, and less than [BoundsInt.xMax](BoundsInt-xMax.md), [BoundsInt.yMax](BoundsInt-yMax.md) and [BoundsInt.zMax](BoundsInt-zMax.md) respectively.
