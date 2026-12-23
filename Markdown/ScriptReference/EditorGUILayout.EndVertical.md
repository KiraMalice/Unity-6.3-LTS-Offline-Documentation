---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorGUILayout.EndVertical.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorGUILayout.EndVertical.html"
source_sha256: 31d177b0ce4e279109946e546cdac4b5e579aa475df1b3a9f7eaf2d49a1acf75
---

# [EditorGUILayout](EditorGUILayout.md).EndVertical

## Declaration

```csharp
public static void EndVertical();
```

### Description

Close a group started with BeginVertical.

Additional resources: [EditorGUILayout.BeginVertical](EditorGUILayout.BeginVertical.md)  
  
![](../../StaticFiles/ScriptRefImages/BeginEndVerticalExample.png)  
*Vertical Compound group.*

```csharp
// Create a Vertical Compound Button
using UnityEngine;
using UnityEditor;

public class EndVerticalCS : EditorWindow
{
    [MenuItem("Examples/Begin-End Vertical usage")]
    static void Init()
    {
        EditorWindow window = GetWindow(typeof(EndVerticalCS));
        window.Show();
    }

    void OnGUI()
    {
        Rect r = EditorGUILayout.BeginVertical("Button");
        if (GUI.Button(r, GUIContent.none))
            Debug.Log("Go here");
        GUILayout.Label("I'm inside the button");
        GUILayout.Label("So am I");
        EditorGUILayout.EndVertical();
    }
}
```
