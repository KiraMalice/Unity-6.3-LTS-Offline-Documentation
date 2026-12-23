---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Overlays.OverlayCanvas.ShowPopup.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Overlays.OverlayCanvas.ShowPopup.html"
source_sha256: c61f4e8e083670dd982a60aa676bb35e3314c430157312cff54fd97e4f91cb6c
---

# [OverlayCanvas](Overlays.OverlayCanvas.md).ShowPopup

## Declaration

```csharp
public void ShowPopup();
```

## Declaration

```csharp
public void ShowPopup(Vector2 position);
```

### Parameters

| Parameter | Description |
| --- | --- |
| position | The GUI position relative to the window. |

### Description

Displays an overlay as a pop-up in a [EditorWindow](EditorWindow.md).

```csharp
using UnityEditor;
using UnityEditor.Overlays;
using UnityEditor.ShortcutManagement;
using UnityEngine;
using UnityEngine.UIElements;

class PopUpOnlyOverlay : Overlay
{
    public PopUpOnlyOverlay()
    {
        displayName = "Pop Me Up";
    }

    public override VisualElement CreatePanelContent()
    {
        return new Label("I'm a pop-up overlay!");
    }

    [Shortcut("PopUpOnlyOverlayExample/Pop Up Overlay",typeof(SceneView), KeyCode.P, ShortcutModifiers.Shift)]
    static void ShowOverlay(ShortcutArguments args)
    {
        var window = args.context as EditorWindow;
        if (window is ISupportsOverlays)
            window.overlayCanvas.ShowPopup<PopUpOnlyOverlay>();
    }
}
.
```
