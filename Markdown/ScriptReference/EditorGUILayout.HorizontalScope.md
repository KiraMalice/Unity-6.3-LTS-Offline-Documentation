---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorGUILayout.HorizontalScope.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorGUILayout.HorizontalScope.html"
source_sha256: 49dd17eb59473b4b0121b506444d9349638824044875f92fec1882550545d165
---

# HorizontalScope

class in
UnityEditor

## Declaration

```csharp

```

### Description

Disposable helper class for managing [BeginHorizontal](EditorGUILayout.BeginHorizontal.md) / [EndHorizontal](EditorGUILayout.EndHorizontal.md).

This is an extension to [HorizontalScope](GUILayout.HorizontalScope.md). It can be used for making compound controls  
  
![](../../StaticFiles/ScriptRefImages/BeginEndHorizontalExample.png)  
*Horizontal Compound group.*

```csharp
using UnityEngine;
using UnityEditor;

// Create a Horizontal Compound Button
class HorizontalScopeExample : EditorWindow
{
    [MenuItem("Examples/Horizontal scope usage")]
    static void Init()
    {
        var window = GetWindow<HorizontalScopeExample>();
        window.Show();
    }

    void OnGUI()
    {
        using (var h = new EditorGUILayout.HorizontalScope("Button"))
        {
            if (GUI.Button(h.rect, GUIContent.none))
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
| [rect](EditorGUILayout.HorizontalScope-rect.md) | The rect of the horizontal group. |

### Constructors

| Constructor | Description |
| --- | --- |
| [EditorGUILayout.HorizontalScope](EditorGUILayout.HorizontalScope-ctor.md) | Create a new HorizontalScope and begin the corresponding horizontal group. |
