---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorGUILayout.VerticalScope.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorGUILayout.VerticalScope.html"
source_sha256: 8648b46302bde73471bd2d0b13542985c8c9013b596beca3b19ef94eff37b048
---

# VerticalScope

class in
UnityEditor

## Declaration

```csharp

```

### Description

Disposable helper class for managing [BeginVertical](EditorGUILayout.BeginVertical.md) / [EndVertical](EditorGUILayout.EndVertical.md).

This is an extension to [VerticalScope](GUILayout.VerticalScope.md). It can be used for making compound controls  
  
![](../../StaticFiles/ScriptRefImages/BeginEndVerticalExample.png)  
*Vertical Compound group.*

```csharp
using UnityEngine;
using UnityEditor;

// Create a Vertical Compound Button
class VerticalScopeExample : EditorWindow
{
    [MenuItem("Examples/Vertical scope usage")]
    static void Init()
    {
        var window = GetWindow<VerticalScopeExample>();
        window.Show();
    }

    void OnGUI()
    {
        using (var v = new EditorGUILayout.VerticalScope("Button"))
        {
            if (GUI.Button(v.rect, GUIContent.none))
                Debug.Log("Go here");
            GUILayout.Label("I'm inside the button");
            GUILayout.Label("So am I");
        }
    }
}
```

### Properties

| Property | Description |
| --- | --- |
| [rect](EditorGUILayout.VerticalScope-rect.md) | The rect of the vertical group. |

### Constructors

| Constructor | Description |
| --- | --- |
| [EditorGUILayout.VerticalScope](EditorGUILayout.VerticalScope-ctor.md) | Create a new VerticalScope and begin the corresponding vertical group. |
