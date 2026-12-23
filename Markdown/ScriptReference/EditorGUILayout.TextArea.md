---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorGUILayout.TextArea.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorGUILayout.TextArea.html"
source_sha256: 43e4228dbdfeef5332828d8642cc409b3722b385c5282091a5556301dea882cb
---

# [EditorGUILayout](EditorGUILayout.md).TextArea

## Declaration

```csharp
public static string TextArea(string text,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static string TextArea(string text,
GUIStyle style,
params GUILayoutOption[] options);
```

### Parameters

| Parameter | Description |
| --- | --- |
| text | The text to edit. |
| style | Optional [GUIStyle](GUIStyle.md). |
| options | An optional list of layout options that specify extra layout properties. Any values passed in here will override settings defined by the `style`.  Additional resources: [GUILayout.Width](GUILayout.Width.md), [GUILayout.Height](GUILayout.Height.md), [GUILayout.MinWidth](GUILayout.MinWidth.md), [GUILayout.MaxWidth](GUILayout.MaxWidth.md), [GUILayout.MinHeight](GUILayout.MinHeight.md), [GUILayout.MaxHeight](GUILayout.MaxHeight.md), [GUILayout.ExpandWidth](GUILayout.ExpandWidth.md), [GUILayout.ExpandHeight](GUILayout.ExpandHeight.md). |

### Returns

**string**
The text entered by the user.

### Description

Make a text area.

This works just like @@[GUILayout.TextArea](GUILayout.TextArea.md)@@ with proper responsiveness to actions like **Select all**, **Copy**, **Paste** in the Editor.  
For Undo support, see [Undo.RecordObject](Undo.RecordObject.md).  
To make the text wrap, set **EditorStyles.textField.wordWrap**.  
  
![](../../StaticFiles/ScriptRefImages/EditorGUILayoutTextArea.png)  
*Quick script editor.*

```csharp
// Simple script that lets you visualize your scripts in an editor window
// This can be expanded to save your scripts also in the editor window.

using UnityEngine;
using UnityEditor;

public class TextAreaExample : EditorWindow
{
    string text = "Nothing Opened...";
    TextAsset txtAsset;
    Vector2 scroll;

    [MenuItem("Examples/TextArea usage")]
    static void Init()
    {
        TextAreaExample window = (TextAreaExample)GetWindow(typeof(TextAreaExample), true, "EditorGUILayout.TextArea");
        window.Show();
    }

    Object source;

    void OnGUI()
    {
        source = EditorGUILayout.ObjectField(source, typeof(Object), true);
        TextAsset newTxtAsset = (TextAsset)source;

        if (newTxtAsset != txtAsset)
            ReadTextAsset(newTxtAsset);

        scroll = EditorGUILayout.BeginScrollView(scroll, GUILayout.Height(position.height - 30));
        text = EditorGUILayout.TextArea(text);
        EditorGUILayout.EndScrollView();
    }

    void ReadTextAsset(TextAsset txt)
    {
        text = txt.text;
        txtAsset = txt;
    }
}
```
