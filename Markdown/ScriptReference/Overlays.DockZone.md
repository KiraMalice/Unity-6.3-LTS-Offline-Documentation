---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Overlays.DockZone.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Overlays.DockZone.html"
source_sha256: 354049713559bc626b525b74f6eb44016bfac4c6ca3939c2d0af8db2981e2035
---

# DockZone

enumeration

## Declaration

```csharp

```

### Description

DockZone describes the area of the screen that an [Overlay](Overlays.Overlay.md) is displayed in.

Use [DockZone](Overlays.DockZone.md) in an [OverlayAttribute](Overlays.OverlayAttribute.md) to set the default location for an [Overlay](Overlays.Overlay.md).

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
| [LeftToolbar](Overlays.DockZone.LeftToolbar.md) | Overlays are displayed in the left toolbar. |
| [RightToolbar](Overlays.DockZone.RightToolbar.md) | Overlays are displayed in the right toolbar. |
| [TopToolbar](Overlays.DockZone.TopToolbar.md) | Overlays are displayed in the top toolbar. |
| [BottomToolbar](Overlays.DockZone.BottomToolbar.md) | Overlays are displayed in the bottom toolbar. |
| [LeftColumn](Overlays.DockZone.LeftColumn.md) | Overlays are displayed in the left column. |
| [RightColumn](Overlays.DockZone.RightColumn.md) | Overlays are displayed in the right column. |
| [Floating](Overlays.DockZone.Floating.md) | Overlays are not bound to a toolbar or column. |
| [LeftDynamicPanel](Overlays.DockZone.LeftDynamicPanel.md) | Overlays are displayed in the left full-height dynamic panel. |
| [RightDynamicPanel](Overlays.DockZone.RightDynamicPanel.md) | Overlays are displayed in the right full-height dynamic panel. |
