---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TrailRenderer.SetPositions.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TrailRenderer.SetPositions.html"
source_sha256: 551b1036db6939de4a85c3efe8546a671562cf640fb826e9ea516e0db957fb6a
---

# [TrailRenderer](TrailRenderer.md).SetPositions

[Switch to Manual](../Manual/class-TrailRenderer.md "Go to TrailRenderer Component in the Manual")

## Declaration

```csharp
public void SetPositions(Vector3[] positions);
```

## Declaration

```csharp
public void SetPositions(NativeArray<Vector3> positions);
```

## Declaration

```csharp
public void SetPositions(NativeSlice<Vector3> positions);
```

### Parameters

| Parameter | Description |
| --- | --- |
| positions | The array of positions to set. |

### Description

Sets the positions of all vertices in the trail.

You can only use this method to modify existing positions in the Trail. You cannot use it to add new positions.  
  
When setting all positions, use this method instead of [SetPosition](TrailRenderer.SetPosition.md) because it is more efficient to set all positions using a single command than to set each position individually.  
  
Additional resources: [positionCount](TrailRenderer-positionCount.md) property.  
  
Additional resources: [SetPosition](TrailRenderer.SetPosition.md) function.
