---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GUILayout.PasswordField.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GUILayout.PasswordField.html"
source_sha256: 85460ac3cfab21a9bc20cd4a15fc4fca7b9d549f78a8bc4b1c5c2139bb06b6fe
---

# [GUILayout](GUILayout.md).PasswordField

## Declaration

```csharp
public static string PasswordField(string password,
char maskChar,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static string PasswordField(string password,
char maskChar,
int maxLength,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static string PasswordField(string password,
char maskChar,
GUIStyle style,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static string PasswordField(string password,
char maskChar,
int maxLength,
GUIStyle style,
params GUILayoutOption[] options);
```

### Parameters

| Parameter | Description |
| --- | --- |
| password | Password to edit. The return value of this function should be assigned back to the string as shown in the example. |
| maskChar | Character to mask the password with. |
| maxLength | The maximum length of the string. If left out, the user can type for ever and ever. |
| style | The style to use. If left out, the `textField` style from the current [GUISkin](GUISkin.md) is used. |

### Returns

**string**
The edited password.

### Description

Make a text field where the user can enter a password.

![](../../StaticFiles/ScriptRefImages/GUILayoutPasswordField.png)
  
*Password field in the Game View.*

```csharp
using UnityEngine;

public class ExampleScript : MonoBehaviour
{
    string passwordToEdit = "My Password";

    void OnGUI()
    {
        // Make a password field that modifies passwordToEdit.
        passwordToEdit = GUILayout.PasswordField(passwordToEdit, "*"[0], 25);
    }
}
```
