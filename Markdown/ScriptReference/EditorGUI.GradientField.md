---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorGUI.GradientField.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorGUI.GradientField.html"
source_sha256: d35e4592488a1c7cfb9a0ff2aa24bde464e22417faae30dac2fc43fed039452c
---

# [EditorGUI](EditorGUI.md).GradientField

## Declaration

```csharp
public static Gradient GradientField(Rect position,
Gradient gradient);
```

## Declaration

```csharp
public static Gradient GradientField(Rect position,
string label,
Gradient gradient);
```

## Declaration

```csharp
public static Gradient GradientField(Rect position,
GUIContent label,
Gradient gradient);
```

## Declaration

```csharp
public static Gradient GradientField(Rect position,
GUIContent label,
Gradient gradient,
bool hdr);
```

## Declaration

```csharp
public static Gradient GradientField(Rect position,
GUIContent label,
Gradient gradient,
bool hdr,
ColorSpace colorSpace);
```

### Parameters

| Parameter | Description |
| --- | --- |
| position | Rectangle on the screen to use for the field. |
| label | Optional label to display in front of the field. |
| gradient | The gradient to edit. |
| hdr | Display the HDR Gradient Editor. |
| colorSpace | Display the gradient and Gradient Editor in this color space. |

### Returns

**Gradient**
The gradient edited by the user.

### Description

Makes a field for editing a [Gradient](Gradient.md).

```csharp
using System.Collections;
using System.Collections.Generic;
using UnityEngine;
using UnityEditor;

public class EditorGUIGradientField : EditorWindow
{
    Gradient gradient = new Gradient();

    [MenuItem("Examples/Gradient Field demo")]
    static void Init()
    {
        EditorWindow window = GetWindow(typeof(EditorGUIGradientField));
        window.position = new Rect(0, 0, 400, 199);
        window.Show();
    }

    void OnGUI()
    {
        gradient = EditorGUI.GradientField(
            new Rect(3, 3, position.width - 6, 50), "Gradient", gradient);
    }
}
```
