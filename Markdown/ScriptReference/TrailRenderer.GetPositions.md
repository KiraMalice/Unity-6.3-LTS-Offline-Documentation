---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TrailRenderer.GetPositions.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TrailRenderer.GetPositions.html"
source_sha256: db58b375cf5ab6349d6e33c8c452795c8269c38406b393fa072919cca8925bcf
---

# [TrailRenderer](TrailRenderer.md).GetPositions

[Switch to Manual](../Manual/class-TrailRenderer.md "Go to TrailRenderer Component in the Manual")

## Declaration

```csharp
public int GetPositions(out Vector3[] positions);
```

## Declaration

```csharp
public int GetPositions(out NativeArray<Vector3> positions);
```

## Declaration

```csharp
public int GetPositions(out NativeSlice<Vector3> positions);
```

### Parameters

| Parameter | Description |
| --- | --- |
| positions | The array of positions to retrieve. |

### Returns

**int**
How many positions were actually stored in the output array.

### Description

Get the positions of all vertices in the trail.

This method is preferred to [GetPosition](TrailRenderer.GetPosition.md) when retrieving all positions, as it is more efficient to get all positions using a single command than to get each position individually.  
  
Additional resources: [positionCount](TrailRenderer-positionCount.md) property.  
  
Additional resources: [GetPosition](TrailRenderer.GetPosition.md) function.
