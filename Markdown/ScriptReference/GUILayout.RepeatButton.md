---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GUILayout.RepeatButton.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GUILayout.RepeatButton.html"
source_sha256: 61c936cda92fe1be375e55bd261fa279fabf3e70f0fc87c76db65e561105e03b
---

# [GUILayout](GUILayout.md).RepeatButton

## Declaration

```csharp
public static bool RepeatButton(Texture image,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static bool RepeatButton(string text,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static bool RepeatButton(GUIContent content,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static bool RepeatButton(Texture image,
GUIStyle style,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static bool RepeatButton(string text,
GUIStyle style,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static bool RepeatButton(GUIContent content,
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
`true` when the holds down the mouse.

### Description

Make a repeating button. The button returns true as long as the user holds down the mouse.

![](../../StaticFiles/ScriptRefImages/GUILayoutButton.png)
  
*Repeat Buttons in the Game View.*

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

        if (GUILayout.RepeatButton(tex))
        {
            Debug.Log("Clicked the image");
        }
        if (GUILayout.RepeatButton("I am a regular Automatic Layout Button"))
        {
            Debug.Log("Clicked Button");
        }
    }
}
```
