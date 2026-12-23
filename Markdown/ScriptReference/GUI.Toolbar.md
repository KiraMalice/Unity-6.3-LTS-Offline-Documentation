---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GUI.Toolbar.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GUI.Toolbar.html"
source_sha256: 4147e3a097e1bf202ec7a21040499bf85920f5c5ca031519bd17a652b2865476
---

# [GUI](GUI.md).Toolbar

## Declaration

```csharp
public static int Toolbar(Rect position,
int selected,
string[] texts);
```

## Declaration

```csharp
public static int Toolbar(Rect position,
int selected,
Texture[] images);
```

## Declaration

```csharp
public static int Toolbar(Rect position,
int selected,
GUIContent[] contents);
```

## Declaration

```csharp
public static int Toolbar(Rect position,
int selected,
string[] texts,
GUIStyle style);
```

## Declaration

```csharp
public static int Toolbar(Rect position,
int selected,
Texture[] images,
GUIStyle style);
```

## Declaration

```csharp
public static int Toolbar(Rect position,
int selected,
GUIContent[] contents,
GUIStyle style);
```

## Declaration

```csharp
public static int Toolbar(Rect position,
int selected,
GUIContent[] contents,
GUIStyle style,
GUI.ToolbarButtonSize buttonSize);
```

### Parameters

| Parameter | Description |
| --- | --- |
| position | Rectangle on the screen to use for the toolbar. |
| selected | The index of the selected button. |
| texts | An array of strings to show on the toolbar buttons. |
| images | An array of textures on the toolbar buttons. |
| contents | An array of text, image and tooltips for the toolbar buttons. |
| style | The style to use. If left out, the `button` style from the current [GUISkin](GUISkin.md) is used. |
| buttonSize | Determines how toolbar button size is calculated. |

### Returns

**int**
The index of the selected button.

### Description

Make a toolbar.

```csharp
using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    public int toolbarInt = 0;
    public string[] toolbarStrings = new string[] {"Toolbar1", "Toolbar2", "Toolbar3"};

    void OnGUI()
    {
        toolbarInt = GUI.Toolbar(new Rect(25, 25, 250, 30), toolbarInt, toolbarStrings);
    }
}
```
