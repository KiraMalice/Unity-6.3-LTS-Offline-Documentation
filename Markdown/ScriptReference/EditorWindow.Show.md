---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorWindow.Show.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorWindow.Show.html"
source_sha256: 54d3410a35e18237c184a9e9a01914a3ae85ea22a616faaa7c857fb241e76f23
---

# [EditorWindow](EditorWindow.md).Show

## Declaration

```csharp
public void Show();
```

## Declaration

```csharp
public void Show(bool immediateDisplay);
```

### Parameters

| Parameter | Description |
| --- | --- |
| immediateDisplay | Immediately display [Show](EditorWindow.Show.md). |

### Description

Show the EditorWindow window.

[EditorWindow.Show](EditorWindow.Show.md) displays any window that has been created.
In the script example below the window is created with no addition functionality.
Many of the script examples in [EditorWindow](EditorWindow.md) are more complex.

```csharp
// Create an empty Editor window and show it

using UnityEditor;
using UnityEngine;

public class ShowWindow : EditorWindow
{
    [MenuItem("Examples/ShowWindow")]
    public static void ShowExample()
    {
        ShowWindow wnd = GetWindow<ShowWindow>();
        wnd.titleContent = new GUIContent("ShowWindow");
        wnd.Show();
    }
}
```
