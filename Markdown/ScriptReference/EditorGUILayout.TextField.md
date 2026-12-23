---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorGUILayout.TextField.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorGUILayout.TextField.html"
source_sha256: c562557b2744a2eb7d15f8c522c2327d686e7c1dde82fa338927907838fe9779
---

# [EditorGUILayout](EditorGUILayout.md).TextField

## Declaration

```csharp
public static string TextField(string text,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static string TextField(string text,
GUIStyle style,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static string TextField(string label,
string text,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static string TextField(string label,
string text,
GUIStyle style,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static string TextField(GUIContent label,
string text,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static string TextField(GUIContent label,
string text,
GUIStyle style,
params GUILayoutOption[] options);
```

### Parameters

| Parameter | Description |
| --- | --- |
| label | Optional label to display in front of the text field. |
| text | The text to edit. |
| style | Optional [GUIStyle](GUIStyle.md). |
| options | An optional list of layout options that specify extra layout properties. Any values passed in here will override settings defined by the `style`.  Additional resources: [GUILayout.Width](GUILayout.Width.md), [GUILayout.Height](GUILayout.Height.md), [GUILayout.MinWidth](GUILayout.MinWidth.md), [GUILayout.MaxWidth](GUILayout.MaxWidth.md), [GUILayout.MinHeight](GUILayout.MinHeight.md), [GUILayout.MaxHeight](GUILayout.MaxHeight.md), [GUILayout.ExpandWidth](GUILayout.ExpandWidth.md), [GUILayout.ExpandHeight](GUILayout.ExpandHeight.md). |

### Returns

**string**
The text entered by the user.

### Description

Make a text field.

This works just like [GUILayout.TextField](GUILayout.TextField.md), but correctly responds to select all, copy, paste etc. in the editor,
and it can have an optional label in front.  
  
![](../../StaticFiles/ScriptRefImages/EditorGUILayoutTextField.png)  
*Changes the name of the selected GameObject.*

```csharp
// Automatically change the name of the selected object via a text field
using UnityEditor;
using UnityEngine;

public class EditorGUILayoutTextField : EditorWindow
{
    [MenuItem("Examples/GUILayout TextField")]
    static void Init()
    {
        EditorWindow window = GetWindow(typeof(EditorGUILayoutTextField));
        window.Show();
    }

    void OnGUI()
    {
        GUILayout.Label("Select an object in the hierarchy view");
        if (Selection.activeGameObject)
            Selection.activeGameObject.name =
                EditorGUILayout.TextField("Object Name: ", Selection.activeGameObject.name);
        this.Repaint();
    }
}
```
