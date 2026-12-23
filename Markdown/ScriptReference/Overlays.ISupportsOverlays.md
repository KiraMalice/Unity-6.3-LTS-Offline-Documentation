---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Overlays.ISupportsOverlays.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Overlays.ISupportsOverlays.html"
source_sha256: 63e49898ef436ae2027a7cc294bfe82fb935871c19c68212a0f891fde1b63c30
---

# ISupportsOverlays

interface in
UnityEditor.Overlays

## Declaration

```csharp

```

### Description

Implement this interface to enable overlays in the [EditorWindow](EditorWindow.md).

When [ISupportsOverlays](Overlays.ISupportsOverlays.md) is implemented, an Overlay Canvas is automatically added to the [VisualElement](UIElements.VisualElement.md) tree for your [EditorWindow](EditorWindow.md). [OverlayAttribute](Overlays.OverlayAttribute.md) will now be able to specify this window type as a valid target for registering an [Overlay](Overlays.Overlay.md).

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
