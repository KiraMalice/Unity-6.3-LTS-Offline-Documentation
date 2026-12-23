---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorGUI.DrawTextureAlpha.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorGUI.DrawTextureAlpha.html"
source_sha256: fec769216c71e2d886de49a528f29cffeae143be97d7f9d4a5d4fba560454410
---

# [EditorGUI](EditorGUI.md).DrawTextureAlpha

## Declaration

```csharp
public static void DrawTextureAlpha(Rect position,
Texture image,
ScaleMode scaleMode = ScaleMode.StretchToFill,
float imageAspect = 0,
float mipLevel = -1);
```

### Parameters

| Parameter | Description |
| --- | --- |
| position | Rectangle on the screen to draw the texture within. |
| image | [Texture](Texture.md) to display. |
| scaleMode | How to scale the image when the aspect ratio of it doesn't fit the aspect ratio to be drawn within. |
| imageAspect | Aspect ratio to use for the source image. If 0 (the default), the aspect ratio from the image is used. |
| mipLevel | What mip-level to sample. If negative, texture will be sampled normally. It sets material \_Mip property. |

### Description

Draws the alpha channel of a texture within a rectangle.

Additional resources: [GUI.color](GUI-color.md), [GUI.contentColor](GUI-contentColor.md)  
  
![](../../StaticFiles/ScriptRefImages/EditorGUIDrawTextureAlpha.png)  
*Alpha texture in an Editor Window.*
