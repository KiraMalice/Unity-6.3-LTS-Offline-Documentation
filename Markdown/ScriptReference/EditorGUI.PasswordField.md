---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorGUI.PasswordField.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorGUI.PasswordField.html"
source_sha256: 1bd42c08ed1fcb625778a55861ae99c728e13ca7df127a83d8376a7aaad72bfb
---

# [EditorGUI](EditorGUI.md).PasswordField

## Declaration

```csharp
public static string PasswordField(Rect position,
string password,
GUIStyle style = EditorStyles.textField);
```

## Declaration

```csharp
public static string PasswordField(Rect position,
string label,
string password,
GUIStyle style = EditorStyles.textField);
```

## Declaration

```csharp
public static string PasswordField(Rect position,
GUIContent label,
string password,
GUIStyle style = EditorStyles.textField);
```

### Parameters

| Parameter | Description |
| --- | --- |
| position | Rectangle on the screen to use for the password field. |
| label | Optional label to display in front of the password field. |
| password | The password to edit. |
| style | Optional [GUIStyle](GUIStyle.md). |

### Returns

**string**
The password entered by the user.

### Description

Makes a text field where the user can enter a password.

This works just like [GUI.PasswordField](GUI.PasswordField.md), but correctly responds to select all, etc. in the editor,
and it can have an optional label in front.  
  
![](../../StaticFiles/ScriptRefImages/EditorGUIPasswordField.png)  
*Password Field in an Editor Window.*

```csharp
using UnityEngine;
using UnityEditor;

// Editor Script that creates a password field and lets you visualize what have you
// typed in a label.

class EditorGUIPasswordField : EditorWindow
{
    string text = "Some text here";

    [MenuItem("Examples/Editor Password field usage")]
    static void Init()
    {
        EditorWindow window = GetWindow<EditorGUIPasswordField>();
        window.Show();
    }

    void OnGUI()
    {
        text = EditorGUI.PasswordField(
            new Rect(3, 3, position.width - 6, 20),
            "Type Something:",
            text);

        EditorGUI.LabelField(
            new Rect(3, 25, position.width - 5, 20),
            "Written Text:",
            text);
    }
}
```
