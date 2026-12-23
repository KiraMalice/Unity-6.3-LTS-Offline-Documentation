---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Overlays.IMGUIOverlay.CreatePanelContent.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Overlays.IMGUIOverlay.CreatePanelContent.html"
source_sha256: 8ef49fd3cea8e30a0c58950cfeefdfbe3be4db820fad7039c3ec2154c5dd14d8
---

# [IMGUIOverlay](Overlays.IMGUIOverlay.md).CreatePanelContent

## Declaration

```csharp
public UIElements.VisualElement CreatePanelContent();
```

### Returns

**VisualElement**
Returns the contents of this [Overlay](Overlays.Overlay.md).

### Description

CreatePanelContent is invoked by the OverlayCanvas when this [Overlay](Overlays.Overlay.md) is shown.

IMGUIOverlay implements this function. The only method IMGUIOverlay must implement is the [IMGUIOverlay.OnGUI](Overlays.IMGUIOverlay.OnGUI.md) method.
