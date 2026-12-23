---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorGUILayout.EndHorizontal.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorGUILayout.EndHorizontal.html"
source_sha256: 861e3bf0e2362c3227d95b7f2b62596cde1a2ae97f92d3db995db0671b142a42
---

# [EditorGUILayout](EditorGUILayout.md).EndHorizontal

## Declaration

```csharp
public static void EndHorizontal();
```

### Description

Close a group started with BeginHorizontal.

Additional resources: [EditorGUILayout.BeginHorizontal](EditorGUILayout.BeginHorizontal.md)  
  
![](../../StaticFiles/ScriptRefImages/BeginEndHorizontalExample.png)  
*Horizontal Compound group.*

```csharp
using UnityEngine;
using UnityEditor;

// Create a Horizontal Compound Button

public class EndHorizontalCS : EditorWindow
{
    [MenuItem("Examples/Begin-End Horizontal usage")]
    static void Init()
    {
        EditorWindow window = GetWindow(typeof(EndHorizontalCS));
        window.Show();
    }

    void OnGUI()
    {
        Rect r = EditorGUILayout.BeginHorizontal("Button");
        if (GUI.Button(r, GUIContent.none))
            Debug.Log("I got pressed");
        GUILayout.Label("I'm inside the button");
        GUILayout.Label("So am I");
        EditorGUILayout.EndHorizontal();
    }
}
```
