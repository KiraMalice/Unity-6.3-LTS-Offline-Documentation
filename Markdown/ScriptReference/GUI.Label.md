---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GUI.Label.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GUI.Label.html"
source_sha256: 5ebb9af44dca45cc52f0b8c77034be52a450e6e493a73f75f1ed14575acea86b
---

# [GUI](GUI.md).Label

## Declaration

```csharp
public static void Label(Rect position,
string text);
```

## Declaration

```csharp
public static void Label(Rect position,
Texture image);
```

## Declaration

```csharp
public static void Label(Rect position,
GUIContent content);
```

## Declaration

```csharp
public static void Label(Rect position,
string text,
GUIStyle style);
```

## Declaration

```csharp
public static void Label(Rect position,
Texture image,
GUIStyle style);
```

## Declaration

```csharp
public static void Label(Rect position,
GUIContent content,
GUIStyle style);
```

### Parameters

| Parameter | Description |
| --- | --- |
| position | Rectangle on the screen to use for the label. |
| text | Text to display on the label. |
| image | [Texture](Texture.md) to display on the label. |
| content | Text, image and tooltip for this label. |
| style | The style to use. If left out, the `label` style from the current [GUISkin](GUISkin.md) is used. |

### Description

Make a text or texture label on screen.

Labels have no user interaction, do not catch mouse clicks and are always rendered in normal style. If you want to make a control that responds visually to user input, use a [Box](GUI.Box.md) control.  
  
Example: Draw the classic Hello World! string:  
  
![](../../StaticFiles/ScriptRefImages/GUILabel.png)  
*Text label on the Game View.*

```csharp
using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    void OnGUI()
    {
        GUI.Label(new Rect(10, 10, 100, 20), "Hello World!");
    }
}
```

Example: Draw a texture on-screen. Labels are also used to display textures, instead of a string, simply pass in a texture:  
  
![](../../StaticFiles/ScriptRefImages/GUILabelTexture.png)  
*Texture Label.*

```csharp
using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    public Texture2D textureToDisplay;

    void OnGUI()
    {
        GUI.Label(new Rect(10, 40, textureToDisplay.width, textureToDisplay.height), textureToDisplay);
    }
}
```
