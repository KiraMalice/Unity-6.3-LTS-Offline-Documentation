---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SceneView.AddOverlayToActiveView.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SceneView.AddOverlayToActiveView.html"
source_sha256: 1c16370794f47c1493bfbd6045fdc22a4851eb7df32272487ed0d8ab1e5cdc6d
---

# [SceneView](SceneView.md).AddOverlayToActiveView

## Declaration

```csharp
public static void AddOverlayToActiveView(T overlay);
```

### Parameters

| Parameter | Description |
| --- | --- |
| overlay | The [Overlay](Overlays.Overlay.md) to add. |

### Description

Add an [Overlay](Overlays.Overlay.md) to be displayed in the last focused Scene View. Overlays added to this static list will be automatically moved to the last active Scene View, and are displayed until removed.

See also [SceneView.RemoveOverlayFromActiveView](SceneView.RemoveOverlayFromActiveView.md).

```csharp
using System;
using System.Linq;
using UnityEditor;
using UnityEditor.EditorTools;
using UnityEditor.Overlays;
using UnityEditor.UIElements;
using UnityEngine;
using UnityEngine.UIElements;

// An EditorTool that shows an Overlay in the active scene view while enabled.
[EditorTool("Overlay Tool Example", typeof(Transform))]
class ToolWithOverlay : EditorTool
{
    ActiveSceneViewOverlay m_Overlay;

    void OnEnable()
    {
        m_Overlay = new ActiveSceneViewOverlay(targets.Cast<Transform>().ToArray());
        SceneView.AddOverlayToActiveView(m_Overlay);
    }

    void OnDisable()
    {
        SceneView.RemoveOverlayFromActiveView(m_Overlay);
    }
}

// A simple Overlay that moves a collection of transforms by some translation.
class ActiveSceneViewOverlay : Overlay
{
    Vector3Field m_Translation;
    Transform[] m_Selection;

    public ActiveSceneViewOverlay(Transform[] selection)
    {
        m_Selection = selection;
    }

    public override VisualElement CreatePanelContent()
    {
        var root = new VisualElement();
        root.Add(m_Translation = new Vector3Field("Translation"));
        root.Add(new Button(MoveSelectionUp) { text = "Move Selection Up" });
        m_Translation.SetValueWithoutNotify(Vector3.up);
        m_Translation.style.minWidth = 300;
        return root;
    }

    void MoveSelectionUp()
    {
        Undo.RecordObjects(m_Selection.ToArray(), "Move Selection");
        foreach (var transform in m_Selection)
            transform.position += m_Translation.value;
    }
}
```
