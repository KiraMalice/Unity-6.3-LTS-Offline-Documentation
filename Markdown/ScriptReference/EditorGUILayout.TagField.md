---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorGUILayout.TagField.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorGUILayout.TagField.html"
source_sha256: fbc2270092260b416fc657970857fb7cb4431bcb47e278c5f6cdc9efe0813a4e
---

# [EditorGUILayout](EditorGUILayout.md).TagField

## Declaration

```csharp
public static string TagField(string tag,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static string TagField(string tag,
GUIStyle style,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static string TagField(string label,
string tag,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static string TagField(string label,
string tag,
GUIStyle style,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static string TagField(GUIContent label,
string tag,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static string TagField(GUIContent label,
string tag,
GUIStyle style,
params GUILayoutOption[] options);
```

### Parameters

| Parameter | Description |
| --- | --- |
| label | Optional label in front of the field. |
| tag | The tag the field shows. |
| style | Optional [GUIStyle](GUIStyle.md). |
| options | An optional list of layout options that specify extra layout properties. Any values passed in here will override settings defined by the `style`.  Additional resources: [GUILayout.Width](GUILayout.Width.md), [GUILayout.Height](GUILayout.Height.md), [GUILayout.MinWidth](GUILayout.MinWidth.md), [GUILayout.MaxWidth](GUILayout.MaxWidth.md), [GUILayout.MinHeight](GUILayout.MinHeight.md), [GUILayout.MaxHeight](GUILayout.MaxHeight.md), [GUILayout.ExpandWidth](GUILayout.ExpandWidth.md), [GUILayout.ExpandHeight](GUILayout.ExpandHeight.md). |

### Returns

**string**
The tag selected by the user.

### Description

Make a tag selection field.

![](../../StaticFiles/ScriptRefImages/EditorGUILayoutTagField.png)
  
*Assign tags on the selected GameObjects.*

```csharp
// Simple editor script that lets you set a tag for the selected GameObjects.
using UnityEditor;
using UnityEngine;

public class EditorGUILayoutTagField : EditorWindow
{
    static string tagStr = "";

    [MenuItem("Examples/Set Tags For Selection")]
    static void Init()
    {
        EditorWindow window = GetWindow(typeof(EditorGUILayoutTagField));
        window.Show();
    }

    void OnGUI()
    {
        tagStr = EditorGUILayout.TagField("Tag for Objects:", tagStr);
        if (GUILayout.Button("Set Tag!"))
        {
            SetTags();
        }
    }

    static void SetTags()
    {
        foreach (GameObject go in Selection.gameObjects)
        {
            go.tag = tagStr;
        }
    }
}
```
