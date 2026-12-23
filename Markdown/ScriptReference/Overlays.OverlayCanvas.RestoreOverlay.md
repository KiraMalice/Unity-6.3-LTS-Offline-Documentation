---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Overlays.OverlayCanvas.RestoreOverlay.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Overlays.OverlayCanvas.RestoreOverlay.html"
source_sha256: c82e8dd54102118ff5f7adad0dac9bf071c740b55436864627e335c4f3833cd2
---

# [OverlayCanvas](Overlays.OverlayCanvas.md).RestoreOverlay

## Declaration

```csharp
public void RestoreOverlay(Overlays.Overlay overlay,
Overlays.SaveData data);
```

### Parameters

| Parameter | Description |
| --- | --- |
| overlay | The [Overlay](Overlays.Overlay.md) to restore. |
| data | The [SaveData](Overlays.SaveData.md) that contains the state to restore. |

### Description

Restores [Overlay](Overlays.Overlay.md) state according to the data parameter.

Call this method to set the overlay's position, visibility, dock area, etc. according to the values in data.
