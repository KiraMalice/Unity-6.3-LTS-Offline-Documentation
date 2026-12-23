---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorGUILayout.MaskField.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorGUILayout.MaskField.html"
source_sha256: 1228f9d5f7ffaa5ad86e11c2b78384469413a63abb18267c5cbd70778b5e2fa8
---

# [EditorGUILayout](EditorGUILayout.md).MaskField

## Declaration

```csharp
public static int MaskField(GUIContent label,
int mask,
string[] displayedOptions,
GUIStyle style,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static int MaskField(string label,
int mask,
string[] displayedOptions,
GUIStyle style,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static int MaskField(GUIContent label,
int mask,
string[] displayedOptions,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static int MaskField(string label,
int mask,
string[] displayedOptions,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static int MaskField(int mask,
string[] displayedOptions,
GUIStyle style,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static int MaskField(int mask,
string[] displayedOptions,
params GUILayoutOption[] options);
```

### Parameters

| Parameter | Description |
| --- | --- |
| label | Prefix label of the field. |
| mask | The current mask to display. |
| displayedOption | A string array containing the labels for each flag. |
| options | An optional list of layout options that specify extra layout properties. Any values passed in here will override settings defined by the `style`.  Additional resources: [GUILayout.Width](GUILayout.Width.md), [GUILayout.Height](GUILayout.Height.md), [GUILayout.MinWidth](GUILayout.MinWidth.md), [GUILayout.MaxWidth](GUILayout.MaxWidth.md), [GUILayout.MinHeight](GUILayout.MinHeight.md), [GUILayout.MaxHeight](GUILayout.MaxHeight.md), [GUILayout.ExpandWidth](GUILayout.ExpandWidth.md), [GUILayout.ExpandHeight](GUILayout.ExpandHeight.md). |

### Returns

**int**
The value modified by the user.

### Description

Make a field for masks.

![](../../StaticFiles/ScriptRefImages/MaskField.png)
  
*Simple window that shows the mask field.*

```csharp
using UnityEngine;
using UnityEditor;

public class MaskFieldExample : EditorWindow
{
    static int flags = 0;
    static string[] options = new string[] {"CanJump", "CanShoot", "CanSwim"};

    [MenuItem("Examples/Mask Field usage")]
    static void Init()
    {
        MaskFieldExample window = (MaskFieldExample)GetWindow(typeof(MaskFieldExample));
        window.Show();
    }

    void OnGUI()
    {
        flags = EditorGUILayout.MaskField("Player Flags", flags, options);

        // Display the flags in disabled toggles
        GUI.enabled = false;
        for (var i = 0; i < options.Length; i++)
        {
            var value = (flags & (1 << i)) != 0;
            EditorGUILayout.Toggle(options[i], value);
        }
        GUI.enabled = true;
    }
}
```
