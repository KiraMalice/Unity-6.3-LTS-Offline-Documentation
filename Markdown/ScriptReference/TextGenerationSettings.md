---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TextGenerationSettings.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TextGenerationSettings.html"
source_sha256: 879ba057d8d5948a0a926740bdc1500c91bbb86dba4ac0bbc3c61c3616ccc27a
---

# TextGenerationSettings

struct in
UnityEngine

/

Implemented in:[UnityEngine.TextRenderingModule](UnityEngine.TextRenderingModule.md)

## Declaration

```csharp

```

### Description

A struct that stores the settings for TextGeneration.

### Properties

| Property | Description |
| --- | --- |
| [alignByGeometry](TextGenerationSettings-alignByGeometry.md) | Use the extents of glyph geometry to perform horizontal alignment rather than glyph metrics. |
| [color](TextGenerationSettings-color.md) | The base color for the text generation. |
| [font](TextGenerationSettings-font.md) | Font to use for generation. |
| [fontSize](TextGenerationSettings-fontSize.md) | Font size. |
| [fontStyle](TextGenerationSettings-fontStyle.md) | Font style. |
| [generateOutOfBounds](TextGenerationSettings-generateOutOfBounds.md) | Continue to generate characters even if the text runs out of bounds. |
| [generationExtents](TextGenerationSettings-generationExtents.md) | Extents that the generator will attempt to fit the text in. |
| [horizontalOverflow](TextGenerationSettings-horizontalOverflow.md) | What happens to text when it reaches the horizontal generation bounds. |
| [lineSpacing](TextGenerationSettings-lineSpacing.md) | The line spacing multiplier. |
| [pivot](TextGenerationSettings-pivot.md) | Generated vertices are offset by the pivot. |
| [resizeTextForBestFit](TextGenerationSettings-resizeTextForBestFit.md) | Should the text be resized to fit the configured bounds? |
| [resizeTextMaxSize](TextGenerationSettings-resizeTextMaxSize.md) | Maximum size for resized text. |
| [resizeTextMinSize](TextGenerationSettings-resizeTextMinSize.md) | Minimum size for resized text. |
| [richText](TextGenerationSettings-richText.md) | Allow rich text markup in generation. |
| [scaleFactor](TextGenerationSettings-scaleFactor.md) | A scale factor for the text. This is useful if the Text is on a Canvas and the canvas is scaled. |
| [textAnchor](TextGenerationSettings-textAnchor.md) | How is the generated text anchored. |
| [updateBounds](TextGenerationSettings-updateBounds.md) | Should the text generator update the bounds from the generated text. |
| [verticalOverflow](TextGenerationSettings-verticalOverflow.md) | What happens to text when it reaches the bottom generation bounds. |
