---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GUI.TextField.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GUI.TextField.html"
source_sha256: 4f160301ae9f22634503170820fac4200b7ccbfead8f4f3bb5b93960e2826764
---

# [GUI](GUI.md).TextField

## Declaration

```csharp
public static string TextField(Rect position,
string text);
```

## Declaration

```csharp
public static string TextField(Rect position,
string text,
int maxLength);
```

## Declaration

```csharp
public static string TextField(Rect position,
string text,
GUIStyle style);
```

## Declaration

```csharp
public static string TextField(Rect position,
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
| style | The style to use. If left out, the `textField` style from the current [GUISkin](GUISkin.md) is used. |

### Returns

**string**
The edited string.

### Description

Make a single-line text field where the user can edit a string.

```csharp
using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    public string stringToEdit = "Hello World";

    void OnGUI()
    {
        // Make a text field that modifies stringToEdit.
        stringToEdit = GUI.TextField(new Rect(10, 10, 200, 20), stringToEdit, 25);
    }
}
```
