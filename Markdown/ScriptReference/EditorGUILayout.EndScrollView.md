---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorGUILayout.EndScrollView.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorGUILayout.EndScrollView.html"
source_sha256: c082afadb42ad8ea0f78cdb6e8338232b84eab65f9427daaea148f923c92e340
---

# [EditorGUILayout](EditorGUILayout.md).EndScrollView

## Declaration

```csharp
public static void EndScrollView();
```

### Description

Ends a scrollview started with a call to BeginScrollView.

![](../../StaticFiles/ScriptRefImages/BeginEndScrollView.png)
  
*Label inside a scroll view.*

```csharp
using UnityEngine;
using UnityEditor;

// Simple Editor Window that creates a scroll view with a Label inside

public class CreateEndScrollViewCS : EditorWindow
{
    Vector2 scrollPos;
    string t = "This is a string inside a Scroll view!";

    [MenuItem("Examples/Write text on ScrollView")]
    static void Init()
    {
        EditorWindow window = GetWindow(typeof(CreateEndScrollViewCS));
        window.Show();
    }

    void OnGUI()
    {
        EditorGUILayout.BeginHorizontal();
        scrollPos =
            EditorGUILayout.BeginScrollView(scrollPos, GUILayout.Width(100), GUILayout.Height(100));
        GUILayout.Label(t);
        EditorGUILayout.EndScrollView();
        if (GUILayout.Button("Add More Text", GUILayout.Width(100), GUILayout.Height(100)))
            t += " \nAnd this is more text!";
        EditorGUILayout.EndHorizontal();
        if (GUILayout.Button("Clear"))
            t = "";
    }
}
```
