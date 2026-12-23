---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LineRenderer.GetPositions.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LineRenderer.GetPositions.html"
source_sha256: c9002e59e14e11080cdff623815fbdaaaa4b71d817b5ba8fba88382f96273b74
---

# [LineRenderer](LineRenderer.md).GetPositions

[Switch to Manual](../Manual/class-LineRenderer.md "Go to LineRenderer Component in the Manual")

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
| positions | The array of positions to retrieve. The array passed should be of at least [positionCount](LineRenderer-positionCount.md) in size. |

### Returns

**int**
How many positions were actually stored in the output array.

### Description

Get the positions of all vertices in the line.

This method is preferred to [GetPosition](LineRenderer.GetPosition.md) when retrieving all positions, as it is more efficient to get all positions using a single command than to get each position individually.  
  
Additional resources: [positionCount](LineRenderer-positionCount.md) property, [GetPosition](LineRenderer.GetPosition.md) function.
