---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Overlays.OverlayCanvas.Add.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Overlays.OverlayCanvas.Add.html"
source_sha256: d641cfa526c508d12d3b64d721c627c7b3d1c9e834446d8f49eb925da9c02380
---

# [OverlayCanvas](Overlays.OverlayCanvas.md).Add(Overlay,bool)

## Declaration

```csharp

```

### Parameters

| Parameter | Description |
| --- | --- |
| overlay | The Overlay to add. |
| show | True to display the Overlay immediately, false to add without displaying. |

### Description

Add an [Overlay](Overlays.Overlay.md) to this canvas. Added Overlays will be displayed in the associated [EditorWindow](EditorWindow.md) until they are removed.

In most cases, Overlays are instantiated automatically using [OverlayAttribute](Overlays.OverlayAttribute.md). However, it is also possible to add and remove Overlays from an [OverlayCanvas](Overlays.OverlayCanvas.md) directly. This is useful for short-lived Overlays that require some context. E.g., as an extension of an Editor.  
  
Overlays added using this method must implement [ITransientOverlay](Overlays.ITransientOverlay.md). An [Overlay](Overlays.Overlay.md) may only belong to a single [OverlayCanvas](Overlays.OverlayCanvas.md). To display an [Overlay](Overlays.Overlay.md) in multiple windows, you must instantiate an [Overlay](Overlays.Overlay.md) for each window.

```csharp
using UnityEditor;
using UnityEngine;
using UnityEditor.Overlays;
using UnityEngine.UIElements;

// Attach this MonoBehaviour to a GameObject to view the example Overlay in the last active Scene View
class OverlayCanvasExample : MonoBehaviour {}

// An Editor for our OverlayCanvasExample MonoBehaviour. This will show and hide the example Overlay when a GameObject
// with the OverlayCanvasExample component is selected and deselected.
[CustomEditor(typeof(OverlayCanvasExample))]
class OverlayCanvasExampleEditor : UnityEditor.Editor
{
    ExampleEditorOverlay m_Overlay;

    void OnEnable()
    {
        // Create a new Overlay with a label indicating the selected GameObject name.
        m_Overlay = new ExampleEditorOverlay(name);
        SceneView.lastActiveSceneView.overlayCanvas.Add(m_Overlay);
    }

    void OnDisable()
    {
        // If the Overlay has not already been closed, close it when this editor is disabled. Added Overlays will
        // persist until they are closed.
        m_Overlay?.Close();
    }
}

class ExampleEditorOverlay : Overlay, ITransientOverlay
{
    // Overlays added directly to the canvas must implement ITransientOverlay, meaning they control their own lifecycle.
    public bool visible => true;

    string m_Message;

    public ExampleEditorOverlay(string message)
    {
        m_Message = message;
    }

    public override VisualElement CreatePanelContent()
    {
        var root = new VisualElement();
        root.Add(new Label(m_Message));
        root.Add(new Button(Close) { text = "Close" });
        return root;
    }
}
```
