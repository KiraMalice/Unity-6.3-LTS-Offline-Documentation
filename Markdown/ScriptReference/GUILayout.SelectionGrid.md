---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GUILayout.SelectionGrid.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GUILayout.SelectionGrid.html"
source_sha256: 43689482f2930710cfea8602c9c519d5d993588872d4d12c172298bda284653d
---

# [GUILayout](GUILayout.md).SelectionGrid

## Declaration

```csharp
public static int SelectionGrid(int selected,
string[] texts,
int xCount,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static int SelectionGrid(int selected,
Texture[] images,
int xCount,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static int SelectionGrid(int selected,
GUIContent[] content,
int xCount,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static int SelectionGrid(int selected,
string[] texts,
int xCount,
GUIStyle style,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static int SelectionGrid(int selected,
Texture[] images,
int xCount,
GUIStyle style,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static int SelectionGrid(int selected,
GUIContent[] contents,
int xCount,
GUIStyle style,
params GUILayoutOption[] options);
```

### Parameters

| Parameter | Description |
| --- | --- |
| selected | The index of the selected button. |
| texts | An array of strings to show on the buttons. |
| images | An array of textures on the buttons. |
| contents | An array of text, image and tooltips for the button. |
| xCount | How many elements to fit in the horizontal direction. The elements will be scaled to fit unless the style defines a fixedWidth to use. The height of the control will be determined from the number of elements. |
| style | The style to use. If left out, the `button` style from the current [GUISkin](GUISkin.md) is used. |
| options | An optional list of layout options that specify extra layouting properties. Any values passed in here will override settings defined by the `style`.  Additional resources: [GUILayout.Width](GUILayout.Width.md), [GUILayout.Height](GUILayout.Height.md), [GUILayout.MinWidth](GUILayout.MinWidth.md), [GUILayout.MaxWidth](GUILayout.MaxWidth.md), [GUILayout.MinHeight](GUILayout.MinHeight.md), [GUILayout.MaxHeight](GUILayout.MaxHeight.md), [GUILayout.ExpandWidth](GUILayout.ExpandWidth.md), [GUILayout.ExpandHeight](GUILayout.ExpandHeight.md). |

### Returns

**int**
The index of the selected button.

### Description

Make a Selection Grid.

![](../../StaticFiles/ScriptRefImages/GUILayoutSelectionGrid.png)
  
*Selection grid in the Game View.*

```csharp
using UnityEngine;

public class ExampleScript : MonoBehaviour
{
    int selGridInt = 0;
    string[] selStrings = {"radio1", "radio2", "radio3"};

    void OnGUI()
    {
        GUILayout.BeginVertical("Box");
        selGridInt = GUILayout.SelectionGrid(selGridInt, selStrings, 1);
        if (GUILayout.Button("Start"))
        {
            Debug.Log("You chose " + selStrings[selGridInt]);
        }
        GUILayout.EndVertical();
    }
}
```
