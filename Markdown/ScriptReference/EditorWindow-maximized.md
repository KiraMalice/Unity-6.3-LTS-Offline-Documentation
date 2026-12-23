---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorWindow-maximized.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorWindow-maximized.html"
source_sha256: 85f3ef3fb9cc003068cd6a4256246abbfa224da14df06bd9ce23aff43343b56f
---

# [EditorWindow](EditorWindow.md).maximized

## Declaration

```csharp
public bool maximized;
```

### Description

Whether or not this window is maximized?

To maximize the custome Editor window to the size of the Unity screen, set `maximized`. It works only when the custom Editor window is docked within Unity.

```csharp
using UnityEditor;
using UnityEngine;
using UnityEngine.UIElements;

public class MaximizedExample : EditorWindow
{
    [MenuItem("Examples/Maximized Window Example")]
    public static void ShowExample()
    {
        MaximizedExample wnd = GetWindow<MaximizedExample>();
        wnd.titleContent = new GUIContent("MaximizedExample");
    }

    public void CreateGUI()
    {
        var toggle = new Toggle("Maximize window");
        toggle.value = this.maximized;
        rootVisualElement.Add(toggle);
    }
}
```
