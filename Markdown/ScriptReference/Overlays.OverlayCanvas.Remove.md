---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Overlays.OverlayCanvas.Remove.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Overlays.OverlayCanvas.Remove.html"
source_sha256: ea682771312d68b170519f879369f8deb29f0c38f3f366a4c6851a3cb7068a16
---

# [OverlayCanvas](Overlays.OverlayCanvas.md).Remove

## Declaration

```csharp
public bool Remove(Overlays.Overlay overlay);
```

### Parameters

| Parameter | Description |
| --- | --- |
| overlay | The Overlay to remove. |

### Returns

**bool**
Returns true if Overlay was found and removed, false if Overlay was not present in OverlayCanvas.

### Description

Remove an [Overlay](Overlays.Overlay.md) from this canvas. Removed Overlays are disassociated from [OverlayCanvas](Overlays.OverlayCanvas.md) and the related [EditorWindow](EditorWindow.md), but not destroyed. This means you are able to move a single [Overlay](Overlays.Overlay.md) between multiple windows.

An [Overlay](Overlays.Overlay.md) may only belong to a single [OverlayCanvas](Overlays.OverlayCanvas.md). To display an [Overlay](Overlays.Overlay.md) in multiple windows, you must instantiate an [Overlay](Overlays.Overlay.md) for each window.
