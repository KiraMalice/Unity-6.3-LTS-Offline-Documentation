---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorPrefs.GetString.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorPrefs.GetString.html"
source_sha256: 83d1a80f540f47cda67fd78d04d9c003c6c7f946273d9d4f5fdeb17eab586af6
---

# [EditorPrefs](EditorPrefs.md).GetString

## Declaration

```csharp
public static string GetString(string key);
```

## Declaration

```csharp
public static string GetString(string key,
string defaultValue = "");
```

### Description

Returns the value corresponding to `key` in the preference file if it exists.

If the value doesn't exist, it will return `defaultValue`. Note that EditorPrefs does not support null strings, so if `defaultValue` is null, an empty string is returned.  
  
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
