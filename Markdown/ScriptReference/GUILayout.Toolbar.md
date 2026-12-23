---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GUILayout.Toolbar.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GUILayout.Toolbar.html"
source_sha256: 4cac24b39a175b87dc3a92fd517099dc4a88f88006dd32f41e376bda66225775
---

# [GUILayout](GUILayout.md).Toolbar

## Declaration

```csharp
public static int Toolbar(int selected,
string[] texts,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static int Toolbar(int selected,
Texture[] images,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static int Toolbar(int selected,
GUIContent[] contents,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static int Toolbar(int selected,
string[] texts,
GUIStyle style,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static int Toolbar(int selected,
Texture[] images,
GUIStyle style,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static int Toolbar(int selected,
GUIContent[] contents,
GUIStyle style,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static int Toolbar(int selected,
string[] texts,
GUIStyle style,
GUI.ToolbarButtonSize buttonSize,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static int Toolbar(int selected,
Texture[] images,
GUIStyle style,
GUI.ToolbarButtonSize buttonSize,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static int Toolbar(int selected,
GUIContent[] contents,
GUIStyle style,
GUI.ToolbarButtonSize buttonSize,
params GUILayoutOption[] options);
```

### Parameters

| Parameter | Description |
| --- | --- |
| selected | The index of the selected button. |
| texts | An array of strings to show on the buttons. |
| images | An array of textures on the buttons. |
| contents | An array of text, image and tooltips for the button. |
| style | The style to use. If left out, the `button` style from the current [GUISkin](GUISkin.md) is used. |
| options | An optional list of layout options that specify extra layouting properties. Any values passed in here will override settings defined by the `style`.  Additional resources: [GUILayout.Width](GUILayout.Width.md), [GUILayout.Height](GUILayout.Height.md), [GUILayout.MinWidth](GUILayout.MinWidth.md), [GUILayout.MaxWidth](GUILayout.MaxWidth.md), [GUILayout.MinHeight](GUILayout.MinHeight.md), [GUILayout.MaxHeight](GUILayout.MaxHeight.md), [GUILayout.ExpandWidth](GUILayout.ExpandWidth.md), [GUILayout.ExpandHeight](GUILayout.ExpandHeight.md). |
| buttonSize | Determines how toolbar button size is calculated. |

### Returns

**int**
The index of the selected button.

### Description

Make a toolbar.

![](../../StaticFiles/ScriptRefImages/GUILayoutToolbar.png)
  
*Toolbar in the Game View.*

```csharp
using UnityEngine;

public class ExampleScript : MonoBehaviour
{
    int toolbarInt = 0;
    string[] toolbarStrings = {"Toolbar1", "Toolbar2", "Toolbar3"};

    void OnGUI()
    {
        toolbarInt = GUILayout.Toolbar(toolbarInt, toolbarStrings);
    }
}
```
