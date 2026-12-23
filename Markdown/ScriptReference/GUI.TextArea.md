---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GUI.TextArea.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GUI.TextArea.html"
source_sha256: 8f05bf64a02e940475f2186ce8f8ab0b422c3dcd81ea9a2149f3b1dda298f12d
---

# [GUI](GUI.md).TextArea

## Declaration

```csharp
public static string TextArea(Rect position,
string text);
```

## Declaration

```csharp
public static string TextArea(Rect position,
string text,
int maxLength);
```

## Declaration

```csharp
public static string TextArea(Rect position,
string text,
GUIStyle style);
```

## Declaration

```csharp
public static string TextArea(Rect position,
string text,
int maxLength,
GUIStyle style);
```

### Parameters

| Parameter | Description |
| --- | --- |
| position | Rectangle on the screen to use for the text field. |
| text | Text to edit. The return value of this function should be assigned back to the string as shown in the example. |
| maxLength | The maximum length of the string. If left out, the user can type for ever and ever. |
| style | The style to use. If left out, the `textArea` style from the current [GUISkin](GUISkin.md) is used. |

### Returns

**string**
The edited string.

### Description

Make a Multi-line text area where the user can edit a string.

```csharp
using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    public string stringToEdit = "Hello World\nI've got 2 lines...";

    void OnGUI()
    {
        // Make a multiline text area that modifies stringToEdit.
        stringToEdit = GUI.TextArea(new Rect(10, 10, 200, 100), stringToEdit, 200);
    }
}
```
