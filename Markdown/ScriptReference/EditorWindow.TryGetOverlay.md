---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorWindow.TryGetOverlay.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorWindow.TryGetOverlay.html"
source_sha256: 5240999f88b559fb48b5a45ba3d6183abfe965b1013410c8e6654661254a17e5
---

# [EditorWindow](EditorWindow.md).TryGetOverlay

## Declaration

```csharp
public bool TryGetOverlay(string id,
out Overlays.Overlay match);
```

### Parameters

| Parameter | Description |
| --- | --- |
| id | ID of the overlay to retrieve. |
| match | Contains the overlay with matching id, or null if no matching overlay was found. |

### Returns

**bool**
Returns true if the overlay was found, false otherwise.

### Description

Get an [Overlay](Overlays.Overlay.md) with matching ID from an EditorWindow canvas.
