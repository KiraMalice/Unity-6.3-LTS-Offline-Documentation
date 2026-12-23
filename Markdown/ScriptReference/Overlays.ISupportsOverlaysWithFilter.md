---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Overlays.ISupportsOverlaysWithFilter.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Overlays.ISupportsOverlaysWithFilter.html"
source_sha256: 7023ac89cb9bf3bd3897445012e20a55fc3d5819d22bc01889e92f96b9229541
---

# ISupportsOverlaysWithFilter

interface in
UnityEditor.Overlays

  

Implements interfaces:[ISupportsOverlays](Overlays.ISupportsOverlays.md)

## Declaration

```csharp

```

### Description

Interface for enabling and filtering out specific overlays in the [EditorWindow](EditorWindow.md).

When [ISupportsOverlaysWithFilter](Overlays.ISupportsOverlaysWithFilter.md) is implemented, an Overlay Canvas is automatically added to the [VisualElement](UIElements.VisualElement.md) tree for your [EditorWindow](EditorWindow.md). Use the [OverlayAttribute](Overlays.OverlayAttribute.md) to specify this window type as a valid target for registering an [Overlay](Overlays.Overlay.md).   
  
 [ISupportsOverlaysWithFilter.IsOverlaySupported](Overlays.ISupportsOverlaysWithFilter.IsOverlaySupported.md) can specify which overlay is allowed in that specific window from the overlays that are registered with [OverlayAttribute](Overlays.OverlayAttribute.md).  
  
 Additional resources: [ISupportsOverlays](Overlays.ISupportsOverlays.md)

```csharp
using System;
using UnityEditor;
using UnityEditor.Overlays;
using UnityEngine;
using UnityEngine.UIElements;

class EditorWindowOverlayExample : EditorWindow, ISupportsOverlays
{
    [MenuItem("Window/Overlay Supported Window Example")]
    static void Init() => GetWindow<EditorWindowOverlayExample>();

    void OnGUI()
    {
        GUILayout.Label("Here is some text");
        GUILayout.FlexibleSpace();
        GUILayout.Label("Plus some more text, but on the bottom of the screen.");
    }
}

[Overlay(typeof(EditorWindowOverlayExample), "Is Mouse Hovering Me?", true)]
class IsMouseHoveringMe : Overlay
{
    Label m_MouseLabel;

    public override VisualElement CreatePanelContent()
    {
        m_MouseLabel = new Label();
        m_MouseLabel.style.minHeight = 40;
        m_MouseLabel.RegisterCallback<MouseEnterEvent>(evt => m_MouseLabel.text = "Mouse is hovering this Overlay content!");
        m_MouseLabel.RegisterCallback<MouseLeaveEvent>(evt => m_MouseLabel.text = "Mouse is not hovering this Overlay content.");
        return m_MouseLabel;
    }
}
```

### Public Methods

| Method | Description |
| --- | --- |
| [IsOverlaySupported](Overlays.ISupportsOverlaysWithFilter.IsOverlaySupported.md) | Implement this function to filter overlays that are added to this window. |
