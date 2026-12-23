---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GUILayout.TextArea.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GUILayout.TextArea.html"
source_sha256: 2f795215403ee481d432cf09a13180b982ea7b624cd850c1b0b4e8b0f07ed65b
---

# [GUILayout](GUILayout.md).TextArea

## Declaration

```csharp
public static string TextArea(string text,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static string TextArea(string text,
int maxLength,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static string TextArea(string text,
GUIStyle style,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static string TextArea(string text,
int maxLength,
GUIStyle style,
params GUILayoutOption[] options);
```

### Parameters

| Parameter | Description |
| --- | --- |
| text | Text to edit. The return value of this function should be assigned back to the string as shown in the example. |
| maxLength | The maximum length of the string. If left out, the user can type for ever and ever. |
| style | The style to use. If left out, the `textField` style from the current [GUISkin](GUISkin.md) is used. |
| options | An optional list of layout options that specify extra layouting properties. Any values passed in here will override settings defined by the `style`.&amp;lt;br&amp;gt; Additional resources: [GUILayout.Width](GUILayout.Width.md), [GUILayout.Height](GUILayout.Height.md), [GUILayout.MinWidth](GUILayout.MinWidth.md), [GUILayout.MaxWidth](GUILayout.MaxWidth.md), [GUILayout.MinHeight](GUILayout.MinHeight.md), [GUILayout.MaxHeight](GUILayout.MaxHeight.md), [GUILayout.ExpandWidth](GUILayout.ExpandWidth.md), [GUILayout.ExpandHeight](GUILayout.ExpandHeight.md). |

### Returns

**string**
The edited string.

### Description

Make a multi-line text field where the user can edit a string.

![](../../StaticFiles/ScriptRefImages/GUILayoutTextArea.png)
  
*Text area in the Game View.*

```csharp
using UnityEngine;

public class ExampleScript : MonoBehaviour
{
    string stringToEdit = "Hello World\nI've got 2 lines...";

    void OnGUI()
    {
        // Make a multiline text area that modifies stringToEdit.
        stringToEdit = GUILayout.TextArea(stringToEdit, 200);
    }
}
```
