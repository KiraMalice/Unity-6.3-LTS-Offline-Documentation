---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GUILayout.Toggle.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GUILayout.Toggle.html"
source_sha256: 8d500e038ad09f121e21a5843f549229f16e02647038ddda0aa9a2f6cbd27782
---

# [GUILayout](GUILayout.md).Toggle

## Declaration

```csharp
public static bool Toggle(bool value,
Texture image,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static bool Toggle(bool value,
string text,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static bool Toggle(bool value,
GUIContent content,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static bool Toggle(bool value,
Texture image,
GUIStyle style,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static bool Toggle(bool value,
string text,
GUIStyle style,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static bool Toggle(bool value,
GUIContent content,
GUIStyle style,
params GUILayoutOption[] options);
```

### Parameters

| Parameter | Description |
| --- | --- |
| value | Is the button on or off? |
| text | Text to display on the button. |
| image | [Texture](Texture.md) to display on the button. |
| content | Text, image and tooltip for this button. |
| style | The style to use. If left out, the `button` style from the current [GUISkin](GUISkin.md) is used. |
| options | An optional list of layout options that specify extra layouting properties. Any values passed in here will override settings defined by the `style`.  Additional resources: [GUILayout.Width](GUILayout.Width.md), [GUILayout.Height](GUILayout.Height.md), [GUILayout.MinWidth](GUILayout.MinWidth.md), [GUILayout.MaxWidth](GUILayout.MaxWidth.md), [GUILayout.MinHeight](GUILayout.MinHeight.md), [GUILayout.MaxHeight](GUILayout.MaxHeight.md), [GUILayout.ExpandWidth](GUILayout.ExpandWidth.md), [GUILayout.ExpandHeight](GUILayout.ExpandHeight.md). |

### Returns

**bool**
The new value of the button.

### Description

Make an on/off toggle button.

![](../../StaticFiles/ScriptRefImages/GUILayoutToggle.png)
  
*Toggle button in the Game View.*

```csharp
using UnityEngine;

public class ExampleScript : MonoBehaviour
{
    // Draws 2 toggle controls, one with a text, the other with an image.
    Texture aTexture;

    bool toggleTxt = false;
    bool toggleImg = false;

    void OnGUI()
    {
        if (!aTexture)
        {
            Debug.LogError("Please assign a texture in the inspector.");
            return;
        }
        toggleTxt = GUILayout.Toggle(toggleTxt, "A Toggle text");
        toggleImg = GUILayout.Toggle(toggleImg, aTexture);
    }
}
```
