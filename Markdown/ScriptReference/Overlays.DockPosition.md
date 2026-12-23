---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Overlays.DockPosition.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Overlays.DockPosition.html"
source_sha256: 7d4db5c876a93962ee01fca254c05fd5340ba5e36a5962de1fbefadc9dcca370
---

# DockPosition

enumeration

## Declaration

```csharp

```

### Description

DockPosition describes the alignment of an [Overlay](Overlays.Overlay.md) within a [DockZone](Overlays.DockZone.md).

Use [DockPosition](Overlays.DockPosition.md) in an [OverlayAttribute](Overlays.OverlayAttribute.md) to set the default location for an Overlay.

```csharp
using UnityEditor;
using UnityEditor.Overlays;
using UnityEngine;
using UnityEngine.UIElements;

// Use OverlayAttribute to specify that in new Scene Views, when this Overlay is first opened it will be in the
// top toolbar, aligned to the left side.
[Overlay(typeof(SceneView), "Docked Top Toolbar, Left Aligned", defaultDockZone = DockZone.TopToolbar, defaultDockPosition = DockPosition.Top)]
class MyOverlay : Overlay
{
    public override VisualElement CreatePanelContent() => new Label("Overlay Contents");
}
```

### Properties

| Property | Description |
| --- | --- |
| [Top](Overlays.DockPosition.Top.md) | The Overlay will be aligned to the top or left of the DockZone. |
| [Bottom](Overlays.DockPosition.Bottom.md) | The Overlay will be aligned to the bottom or right of the DockZone. |
