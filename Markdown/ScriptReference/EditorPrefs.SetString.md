---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorPrefs.SetString.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorPrefs.SetString.html"
source_sha256: 5982e77a1b5570ae960172534b97cba99ca6f8d7651a74884ed48d23ac3acd81
---

# [EditorPrefs](EditorPrefs.md).SetString

## Declaration

```csharp
public static void SetString(string key,
string value);
```

### Description

Sets the value of the preference identified by `key`. Note that EditorPrefs does not support null strings and will store an empty string instead.

![](../../StaticFiles/ScriptRefImages/QuickNotes.png)
  
*Quick notes that last between Unity Sessions.*

```csharp
// Simple Editor Script that lets you create / save quick notes
// Between Unity Sessions.

using UnityEngine;
using UnityEditor;

public class ExampleClass : EditorWindow
{
    string note = "Notes:\n->\n->";

    [MenuItem("Examples/QuickNotes")]
    static void Init()
    {
        ExampleClass window = (ExampleClass)EditorWindow.GetWindow(typeof(ExampleClass));
        window.Show();
    }

    void OnGUI()
    {
        note = EditorGUILayout.TextArea(note,
            GUILayout.Width(position.width - 5),
            GUILayout.Height(position.height - 30));
        EditorGUILayout.BeginHorizontal();
        if (GUILayout.Button("Reset"))
            note = "";
        if (GUILayout.Button("Clear Story", GUILayout.Width(72)))
        {
            note = "Notes:\n->\n->";
        }
        EditorGUILayout.EndHorizontal();
    }

    void OnFocus()
    {
        if (EditorPrefs.HasKey("QuickNotes"))
            note = EditorPrefs.GetString("QuickNotes");
    }

    void OnLostFocus()
    {
        EditorPrefs.SetString("QuickNotes", note);
    }

    void OnDestroy()
    {
        EditorPrefs.SetString("QuickNotes", note);
    }
}
```
