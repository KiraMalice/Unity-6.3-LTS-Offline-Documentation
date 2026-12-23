---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorWindow-windowFocusChanged.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorWindow-windowFocusChanged.html"
source_sha256: 507780f949487c042816b58810189fc401d16e7d354d00aebbfc72e1f870fa9b
---

# [EditorWindow](EditorWindow.md).windowFocusChanged

## Declaration

```csharp

```

### Description

Called whenever the focused editor window is changed.

```csharp
using UnityEditor;
using UnityEngine;
using UnityEngine.UIElements;

public class FocusedWindowTracker : EditorWindow
{
    [MenuItem("Window/Focused Window Tracker")]
    private static void ShowTracker() => GetWindow<FocusedWindowTracker>();

    private void CreateGUI()
    {
        var label = new Label("I'm logging every focused window");
        rootVisualElement.Add(label);
    }

    private void OnEnable()
    {
        EditorWindow.windowFocusChanged += TrackFocusedWindow;
    }

    private void OnDisable()
    {
        EditorWindow.windowFocusChanged -= TrackFocusedWindow;
    }

    private static void TrackFocusedWindow()
    {
        Debug.Log($"Current focused window is {focusedWindow.titleContent.text}.");
    }
}
```
