---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/CameraEditor.CreatePreviewOverlay.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/CameraEditor.CreatePreviewOverlay.html"
source_sha256: 7376a50f1f7751d9b60356fc995b53ea24d8ca42b9aa1358646c5d02e9a1714b
---

**Method group is Obsolete**

# [CameraEditor](CameraEditor.md).CreatePreviewOverlay

## Declaration

```csharp
Obsolete 


public Overlays.Overlay CreatePreviewOverlay(Camera cam);
```

### Parameters

| Parameter | Description |
| --- | --- |
| cam | The selected [Camera](Camera.md). |

### Returns

**Overlay**
The [Overlay](Overlays.Overlay.md) to show when this editor is enabled.

### Description

Creates an [Overlay](Overlays.Overlay.md) preview of the selected camera.

Override this function to create a custom [Overlay](Overlays.Overlay.md) to display when the Camera editor is active.
