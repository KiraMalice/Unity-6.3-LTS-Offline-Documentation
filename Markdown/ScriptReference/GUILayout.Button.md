---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GUILayout.Button.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GUILayout.Button.html"
source_sha256: 5376d1eed5755539309eeb5fda312986646eb3d4a014df37394838ceb10705dc
---

# [GUILayout](GUILayout.md).Button

## Declaration

```csharp
public static bool Button(Texture image,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static bool Button(string text,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static bool Button(GUIContent content,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static bool Button(Texture image,
GUIStyle style,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static bool Button(string text,
GUIStyle style,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static bool Button(GUIContent content,
GUIStyle style,
params GUILayoutOption[] options);
```

### Parameters

| Parameter | Description |
| --- | --- |
| text | Text to display on the button. |
| image | [Texture](Texture.md) to display on the button. |
| content | Text, image and tooltip for this button. |
| style | The style to use. If left out, the `button` style from the current [GUISkin](GUISkin.md) is used. |
| options | An optional list of layout options that specify extra layouting properties. Any values passed in here will override settings defined by the `style`.  Additional resources: [GUILayout.Width](GUILayout.Width.md), [GUILayout.Height](GUILayout.Height.md), [GUILayout.MinWidth](GUILayout.MinWidth.md), [GUILayout.MaxWidth](GUILayout.MaxWidth.md), [GUILayout.MinHeight](GUILayout.MinHeight.md), [GUILayout.MaxHeight](GUILayout.MaxHeight.md), [GUILayout.ExpandWidth](GUILayout.ExpandWidth.md), [GUILayout.ExpandHeight](GUILayout.ExpandHeight.md). |

### Returns

**bool**
`true` when the users clicks the button.

### Description

Make a single press button.

Create a [Button](GUILayout.Button.md) that can be pressed and released as
a normal button. When this [Button](GUILayout.Button.md) is released the Button returns the
expected `true` value. If the mouse is moved off the button it is not clicked.  
  
![](../../StaticFiles/ScriptRefImages/GUILayoutButton.png)  
*Buttons in the Game View.*

```csharp
using UnityEngine;

public class ExampleScript : MonoBehaviour
{
    // Draws a button with an image and a button with text
    Texture tex;

    void OnGUI()
    {
        if (!tex)
        {
            Debug.LogError("No texture found, please assign a texture on the inspector");
        }

        if (GUILayout.Button(tex))
        {
            Debug.Log("Clicked the image");
        }
        if (GUILayout.Button("I am a regular Automatic Layout Button"))
        {
            Debug.Log("Clicked Button");
        }
    }
}
```
