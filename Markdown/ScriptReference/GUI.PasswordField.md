---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GUI.PasswordField.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GUI.PasswordField.html"
source_sha256: 54ac2f3a9fd07795706830422958c5bec53405daa4a12806016a3570b7019845
---

# [GUI](GUI.md).PasswordField

## Declaration

```csharp
public static string PasswordField(Rect position,
string password,
char maskChar);
```

## Declaration

```csharp
public static string PasswordField(Rect position,
string password,
char maskChar,
int maxLength);
```

## Declaration

```csharp
public static string PasswordField(Rect position,
string password,
char maskChar,
GUIStyle style);
```

## Declaration

```csharp
public static string PasswordField(Rect position,
string password,
char maskChar,
int maxLength,
GUIStyle style);
```

### Parameters

| Parameter | Description |
| --- | --- |
| position | Rectangle on the screen to use for the text field. |
| password | Password to edit. The return value of this function should be assigned back to the string as shown in the example. |
| maskChar | Character to mask the password with. |
| maxLength | The maximum length of the string. If left out, the user can type for ever and ever. |
| style | The style to use. If left out, the `textField` style from the current [GUISkin](GUISkin.md) is used. |

### Returns

**string**
The edited password.

### Description

Make a text field where the user can enter a password.

```csharp
using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    public string passwordToEdit = "My Password";

    void OnGUI()
    {
        passwordToEdit = GUI.PasswordField(new Rect(10, 10, 200, 20), passwordToEdit, "*"[0], 25);
    }
}
```
