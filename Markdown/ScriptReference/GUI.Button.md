---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GUI.Button.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GUI.Button.html"
source_sha256: d0a4855084aaf0ace56d7f1e8016c21701efc059a2b618968932a4b83735fd1d
---

# [GUI](GUI.md).Button

## Declaration

```csharp
public static bool Button(Rect position,
string text);
```

## Declaration

```csharp
public static bool Button(Rect position,
Texture image);
```

## Declaration

```csharp
public static bool Button(Rect position,
GUIContent content);
```

## Declaration

```csharp
public static bool Button(Rect position,
string text,
GUIStyle style);
```

## Declaration

```csharp
public static bool Button(Rect position,
Texture image,
GUIStyle style);
```

## Declaration

```csharp
public static bool Button(Rect position,
GUIContent content,
GUIStyle style);
```

### Parameters

| Parameter | Description |
| --- | --- |
| position | Rectangle on the screen to use for the button. |
| text | Text to display on the button. |
| image | [Texture](Texture.md) to display on the button. |
| content | Text, image and tooltip for this button. |
| style | The style to use. If left out, the `button` style from the current [GUISkin](GUISkin.md) is used. |

### Returns

**bool**
`true` when the users clicks the button.

### Description

Make a single press button. The user clicks them and something happens immediately.

```csharp
// Draws 2 buttons, one with an image, and other with a text
// And print a message when they got clicked.

using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    public Texture btnTexture;

    void OnGUI()
    {
        if (!btnTexture)
        {
            Debug.LogError("Please assign a texture on the inspector");
            return;
        }

        if (GUI.Button(new Rect(10, 10, 50, 50), btnTexture))
            Debug.Log("Clicked the button with an image");

        if (GUI.Button(new Rect(10, 70, 50, 30), "Click"))
            Debug.Log("Clicked the button with text");
    }
}
```
