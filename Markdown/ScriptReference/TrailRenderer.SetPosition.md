---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TrailRenderer.SetPosition.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TrailRenderer.SetPosition.html"
source_sha256: 70a1b89c4eb7b9f2dc065a85591ec6208e2ea29e3489be59d8d6bd1bad697a2d
---

# [TrailRenderer](TrailRenderer.md).SetPosition

[Switch to Manual](../Manual/class-TrailRenderer.md "Go to TrailRenderer Component in the Manual")

## Declaration

```csharp
public void SetPosition(int index,
Vector3 position);
```

### Parameters

| Parameter | Description |
| --- | --- |
| index | Which position to set. |
| position | The new position. |

### Description

Set the position of a vertex in the trail.

You can only use this method to modify existing positions in the Trail. You cannot use it to add new positions.  
  
When setting multiple positions, consider using [SetPositions](TrailRenderer.SetPositions.md) instead because it is much faster than making individual function calls for each position.  
  
Additional resources: [positionCount](TrailRenderer-positionCount.md) property.
