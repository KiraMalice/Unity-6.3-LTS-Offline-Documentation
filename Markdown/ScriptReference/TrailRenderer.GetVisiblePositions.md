---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TrailRenderer.GetVisiblePositions.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TrailRenderer.GetVisiblePositions.html"
source_sha256: 19abf19a1c21c000d78d9eeeadec156288473c2f50ae38a2bbb23b7bf5448120
---

# [TrailRenderer](TrailRenderer.md).GetVisiblePositions

[Switch to Manual](../Manual/class-TrailRenderer.md "Go to TrailRenderer Component in the Manual")

## Declaration

```csharp
public int GetVisiblePositions(out Vector3[] positions);
```

## Declaration

```csharp
public int GetVisiblePositions(out NativeArray<Vector3> positions);
```

## Declaration

```csharp
public int GetVisiblePositions(out NativeSlice<Vector3> positions);
```

### Parameters

| Parameter | Description |
| --- | --- |
| positions | The array of positions to retrieve. |

### Returns

**int**
How many positions were actually stored in the output array.

### Description

Get the visible positions of all vertices in the trail.

This method is similar to [GetPositions](TrailRenderer.GetPositions.md), except that it will not return positions that the Trail Renderer created while [emitting](TrailRenderer-emitting.md) was set to `false`.
