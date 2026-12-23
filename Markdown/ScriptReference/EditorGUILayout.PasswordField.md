---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorGUILayout.PasswordField.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorGUILayout.PasswordField.html"
source_sha256: c1582baf1037553820fae609abe3a9f864d00c384f3bed6367c8cf71889c6b66
---

# [EditorGUILayout](EditorGUILayout.md).PasswordField

## Declaration

```csharp
public static string PasswordField(string password,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static string PasswordField(string password,
GUIStyle style,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static string PasswordField(string label,
string password,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static string PasswordField(string label,
string password,
GUIStyle style,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static string PasswordField(GUIContent label,
string password,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static string PasswordField(GUIContent label,
string password,
GUIStyle style,
params GUILayoutOption[] options);
```

### Parameters

| Parameter | Description |
| --- | --- |
| label | Optional label to display in front of the password field. |
| password | The password to edit. |
| style | Optional [GUIStyle](GUIStyle.md). |
| options | An optional list of layout options that specify extra layout properties. Any values passed in here will override settings defined by the `style`.  Additional resources: [GUILayout.Width](GUILayout.Width.md), [GUILayout.Height](GUILayout.Height.md), [GUILayout.MinWidth](GUILayout.MinWidth.md), [GUILayout.MaxWidth](GUILayout.MaxWidth.md), [GUILayout.MinHeight](GUILayout.MinHeight.md), [GUILayout.MaxHeight](GUILayout.MaxHeight.md), [GUILayout.ExpandWidth](GUILayout.ExpandWidth.md), [GUILayout.ExpandHeight](GUILayout.ExpandHeight.md). |

### Returns

**string**
The password entered by the user.

### Description

Make a text field where the user can enter a password.

This works just like [GUILayout.PasswordField](GUILayout.PasswordField.md), but correctly responds to select all, etc. in the editor,
and it can have an optional label in front.  
  
![](../../StaticFiles/ScriptRefImages/EditorGUILayoutPasswordField.png)  
*Simple window that visualizes what you have typed in the password field.*

```csharp
// Editor Script that creates a password field and lets you
// visualize what have you typed in a label.

using UnityEditor;
using UnityEngine;

public class ExampleClass : EditorWindow
{
    string text  = "Some text here";

    [MenuItem("Examples/Editor Password field usage")]
    static void Init()
    {
        ExampleClass window = (ExampleClass)GetWindow(typeof(ExampleClass));
        window.Show();
    }

    void OnGUI()
    {
        text = EditorGUILayout.PasswordField("Type Something:", text);
        EditorGUILayout.LabelField("Written Text:", text);
    }
}
```
