---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GUI.Toggle.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GUI.Toggle.html"
source_sha256: 3f4abec7eac4f048401da15b6d0f1cffc39f7a12a4c072ce8436cd30dab97b35
---

# [GUI](GUI.md).Toggle

## Declaration

```csharp
public static bool Toggle(Rect position,
bool value,
string text);
```

## Declaration

```csharp
public static bool Toggle(Rect position,
bool value,
Texture image);
```

## Declaration

```csharp
public static bool Toggle(Rect position,
bool value,
GUIContent content);
```

## Declaration

```csharp
public static bool Toggle(Rect position,
bool value,
string text,
GUIStyle style);
```

## Declaration

```csharp
public static bool Toggle(Rect position,
bool value,
Texture image,
GUIStyle style);
```

## Declaration

```csharp
public static bool Toggle(Rect position,
bool value,
GUIContent content,
GUIStyle style);
```

### Parameters

| Parameter | Description |
| --- | --- |
| position | Rectangle on the screen to use for the button. |
| value | Is this button on or off? |
| text | Text to display on the button. |
| image | [Texture](Texture.md) to display on the button. |
| content | Text, image and tooltip for this button. |
| style | The style to use. If left out, the `toggle` style from the current [GUISkin](GUISkin.md) is used. |

### Returns

**bool**
The new value of the button.

### Description

Make an on/off toggle button.

```csharp
// Draws 2 toggle controls, one with a text, the other with an image.

using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    public Texture aTexture;

    private bool toggleTxt = false;
    private bool toggleImg = false;

    void OnGUI()
    {
        if (!aTexture)
        {
            Debug.LogError("Please assign a texture in the inspector.");
            return;
        }

        toggleTxt = GUI.Toggle(new Rect(10, 10, 100, 30), toggleTxt, "A Toggle text");
        toggleImg = GUI.Toggle(new Rect(10, 50, 50, 50), toggleImg, aTexture);
    }
}
```
