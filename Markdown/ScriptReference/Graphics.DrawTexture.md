---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Graphics.DrawTexture.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Graphics.DrawTexture.html"
source_sha256: b5c468c9425ee9734c352748ea73b67cdee982323a75f0d6432758e58f595371
---

# [Graphics](Graphics.md).DrawTexture

## Declaration

```csharp
public static void DrawTexture(Rect screenRect,
Texture texture,
Material mat = null,
int pass = -1);
```

## Declaration

```csharp
public static void DrawTexture(Rect screenRect,
Texture texture,
int leftBorder,
int rightBorder,
int topBorder,
int bottomBorder,
Material mat = null,
int pass = -1);
```

## Declaration

```csharp
public static void DrawTexture(Rect screenRect,
Texture texture,
Rect sourceRect,
int leftBorder,
int rightBorder,
int topBorder,
int bottomBorder,
Material mat = null,
int pass = -1);
```

## Declaration

```csharp
public static void DrawTexture(Rect screenRect,
Texture texture,
Rect sourceRect,
int leftBorder,
int rightBorder,
int topBorder,
int bottomBorder,
Color color,
Material mat = null,
int pass = -1);
```

### Parameters

| Parameter | Description |
| --- | --- |
| screenRect | Rectangle on the screen to use for the texture. In pixel coordinates with (0,0) in the upper-left corner. |
| texture | [Texture](Texture.md) to draw. |
| sourceRect | Region of the texture to use. In normalized coordinates with (0,0) in the bottom-left corner. |
| leftBorder | Number of pixels from the left that are not affected by scale. |
| rightBorder | Number of pixels from the right that are not affected by scale. |
| topBorder | Number of pixels from the top that are not affected by scale. |
| bottomBorder | Number of pixels from the bottom that are not affected by scale. |
| color | [Color](Color.md) that modulates the output. The neutral value is (0.5, 0.5, 0.5, 0.5). Set as vertex color for the shader. |
| mat | Custom [Material](Material.md) that can be used to draw the texture. Unity passes the texture into the shader as `_MainTex`. If null is passed, a default material with the Internal-GUITexture.shader is used. |
| pass | If -1 (default), draws all passes in the material. Otherwise, draws given pass only. |

### Description

Draw a texture in screen coordinates.

If you want to draw a texture from inside of OnGUI code, you should only do that from [EventType.Repaint](EventType.Repaint.md)
events. It's probably better to use [GUI.DrawTexture](GUI.DrawTexture.md) for GUI code.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    // Draws a texture on the screen at 10, 10 with 100 width, 100 height.

    Texture aTexture;

    void OnGUI()
    {
        if (Event.current.type.Equals(EventType.Repaint))
        {
            Graphics.DrawTexture(new Rect(10, 10, 100, 100), aTexture);
        }
    }
}
```
