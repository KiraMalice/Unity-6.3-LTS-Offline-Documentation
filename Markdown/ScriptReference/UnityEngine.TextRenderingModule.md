---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UnityEngine.TextRenderingModule.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UnityEngine.TextRenderingModule.html"
source_sha256: a13347895002ed2b18881b9ae15f47e4b0142b6b2b898af6ee48c10ded869899
---

# UnityEngine.TextRenderingModule

## Declaration

```csharp

```

### Description

This is a legacy module that is not supported anymore. Use UI Toolkit or uGUI instead.

The TextRendering module provides access to Unity's text rendering system.

### Classes

| Class | Description |
| --- | --- |
| [Font](Font.md) | Script interface for font assets. |
| [TextGenerator](TextGenerator.md) | Class that can be used to generate text for rendering. |
| [TextMesh](TextMesh.md) | The TextMesh component allows you to display text in 3D text mesh component.This component dynamically generates a mesh that fits the text specified as input, it is great to make world space UI like displaying names above characters like the example below.Note that Text Mesh Pro is now the preferred solution for creating 3D text as it's more feature complete compared to TextMesh. |

### Structs

| Struct | Description |
| --- | --- |
| [CharacterInfo](CharacterInfo.md) | Specification for how to render a character from the font texture. See Font.characterInfo. |
| [TextGenerationSettings](TextGenerationSettings.md) | A struct that stores the settings for TextGeneration. |
| [UICharInfo](UICharInfo.md) | Class that specifies some information about a renderable character. |
| [UILineInfo](UILineInfo.md) | Information about a generated line of text. |
| [UIVertex](UIVertex.md) | Vertex class used by a Canvas for managing vertices. |

### Enumerations

| Enumeration | Description |
| --- | --- |
| [FontStyle](FontStyle.md) | Font Style applied to GUI Texts, Text Meshes or GUIStyles. |
| [HorizontalWrapMode](HorizontalWrapMode.md) | Wrapping modes for text that reaches the horizontal boundary. |
| [TextAlignment](TextAlignment.md) | How multiline text should be aligned. |
| [TextAnchor](TextAnchor.md) | Where the anchor of the text is placed. |
| [TextGeneratorType](TextGeneratorType.md) | Defines the types of text generators to use. |
| [VerticalWrapMode](VerticalWrapMode.md) | Wrapping modes for text that reaches the vertical boundary. |
