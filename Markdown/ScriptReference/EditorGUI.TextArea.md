---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorGUI.TextArea.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorGUI.TextArea.html"
source_sha256: 5097a7908f8554b51f07cceef56be4d2709095f847aa9e18ffd6e20205694075
---

# [EditorGUI](EditorGUI.md).TextArea

## Declaration

```csharp
public static string TextArea(Rect position,
string text,
GUIStyle style = EditorStyles.textField);
```

### Parameters

| Parameter | Description |
| --- | --- |
| position | Rectangle on the screen to use for the text field. |
| text | The text to edit. |
| style | Optional [GUIStyle](GUIStyle.md). |

### Returns

**string**
The text entered by the user.

### Description

Makes a text area.

This works just like [GUI.TextArea](GUI.TextArea.md), but correctly responds to select all, copy, paste etc. in the editor.  
  
![](../../StaticFiles/ScriptRefImages/EditorGUITextArea.png)  
*Text Area in an Editor Window.*

```csharp
using UnityEngine;
using UnityEditor;

// Create a window where you can have notes
// This doesnt preserve the notes between sessions.
//
// check EditorPrefs Get/SetString to save the notes.

class EditorGUITextArea : EditorWindow
{
    string note = "Notes:\n->";

    [MenuItem("Examples/Notes")]
    static void Init()
    {
        EditorWindow window = GetWindow<EditorGUITextArea>();
        window.position = new Rect(0, 0, 350, 70);
        window.Show();
    }

    void OnGUI()
    {
        note = EditorGUI.TextArea(new Rect(3, 3, position.width - 6, position.height - 35), note);
        if (GUI.Button(new Rect(0, position.height - 30, position.width, 25), "Close"))
        {
            this.Close();
        }
    }
}
```
