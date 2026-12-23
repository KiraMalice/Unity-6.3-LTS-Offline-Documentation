---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GUILayout.TextField.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GUILayout.TextField.html"
source_sha256: c5021bf50e914c11b84de611d356a285b8a5b4249fbe7905b83525e22958c103
---

# [GUILayout](GUILayout.md).TextField

## Declaration

```csharp
public static string TextField(string text,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static string TextField(string text,
int maxLength,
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
public static string TextField(string text,
int maxLength,
GUIStyle style,
params GUILayoutOption[] options);
```

### Parameters

| Parameter | Description |
| --- | --- |
| text | Text to edit. The return value of this function should be assigned back to the string as shown in the example. |
| maxLength | The maximum length of the string. If left out, the user can type for ever and ever. |
| style | The style to use. If left out, the `textArea` style from the current [GUISkin](GUISkin.md) is used. |
| options | An optional list of layout options that specify extra layouting properties. Any values passed in here will override settings defined by the `style`.  Additional resources: [GUILayout.Width](GUILayout.Width.md), [GUILayout.Height](GUILayout.Height.md), [GUILayout.MinWidth](GUILayout.MinWidth.md), [GUILayout.MaxWidth](GUILayout.MaxWidth.md), [GUILayout.MinHeight](GUILayout.MinHeight.md), [GUILayout.MaxHeight](GUILayout.MaxHeight.md), [GUILayout.ExpandWidth](GUILayout.ExpandWidth.md), [GUILayout.ExpandHeight](GUILayout.ExpandHeight.md). |

### Returns

**string**
The edited string.

### Description

Make a single-line text field where the user can edit a string.

![](../../StaticFiles/ScriptRefImages/GUILayoutTextField.png)
  
*Text field in the GameView.*

```csharp
using UnityEngine;

public class ExampleScript : MonoBehaviour
{
    string stringToEdit = "Hello World";

    void OnGUI()
    {
        // Make a text field that modifies stringToEdit.
        stringToEdit = GUILayout.TextField(stringToEdit, 25);
    }
}
```
