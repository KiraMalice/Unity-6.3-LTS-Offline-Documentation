---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Handles.SnapToGrid.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Handles.SnapToGrid.html"
source_sha256: a04e3a0a5c6b3c7113af898a25b0310c65808aba6cfd1fabfbfe2ac6f6d03285
---

# [Handles](Handles.md).SnapToGrid

## Declaration

```csharp
public static void SnapToGrid(Transform[] transforms,
SnapAxis axis);
```

## Declaration

```csharp
public static void SnapToGrid(Vector3[] positions,
SnapAxis axis);
```

### Parameters

| Parameter | Description |
| --- | --- |
| transforms | The transforms to snap. |
| positions | The positions to snap. |
| axis | The axes on which to apply snapping. |

### Description

Rounds each [Transform.position](Transform-position.md) or [Vector3](Vector3.md) to the closest multiple of [EditorSnapSettings.gridSize](EditorSnapSettings-gridSize.md).
