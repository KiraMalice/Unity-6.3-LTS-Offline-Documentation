---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.MeshGenerationContext.DrawText.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.MeshGenerationContext.DrawText.html"
source_sha256: 7c638a13cfa6bbaff3791022d6f1f4273cf0529e1cd1281dd00e6af20f337916
---

# [MeshGenerationContext](UIElements.MeshGenerationContext.md).DrawText

## Declaration

```csharp
public void DrawText(string text,
Vector2 pos,
float fontSize,
Color color,
TextCore.Text.FontAsset font);
```

### Parameters

| Parameter | Description |
| --- | --- |
| text | The text to display. |
| pos | The start position where the text will be displayed. |
| fontSize | The font size to use. |
| color | The text color. |
| font | The font asset to use. If the value is null, the font asset of the VisualElement style is used instead. For more information, refer to [IStyle.unityFontDefinition](UIElements.IStyle-unityFontDefinition.md). |

### Description

Draw a string of text.
