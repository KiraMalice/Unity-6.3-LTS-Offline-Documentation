---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TextGenerator.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TextGenerator.html"
source_sha256: 21551c8c2b0214beb4429dc5706158d6d8eab86d5f78c41642912b6da5619202
---

# TextGenerator

class in
UnityEngine

/

Implemented in:[UnityEngine.TextRenderingModule](UnityEngine.TextRenderingModule.md)

## Declaration

```csharp

```

### Description

Class that can be used to generate text for rendering.

Caches vertices, character info, and line info for memory friendlyness.

```csharp
using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    public Font font;
    void Start()
    {
        TextGenerationSettings settings = new TextGenerationSettings();
        settings.textAnchor = TextAnchor.MiddleCenter;
        settings.color = Color.red;
        settings.generationExtents = new Vector2(500.0F, 200.0F);
        settings.pivot = Vector2.zero;
        settings.richText = true;
        settings.font = font;
        settings.fontSize = 32;
        settings.fontStyle = FontStyle.Normal;
        settings.verticalOverflow = VerticalWrapMode.Overflow;
        TextGenerator generator = new TextGenerator();
        generator.Populate("I am a string", settings);
        Debug.Log("I generated: " + generator.vertexCount + " verts!");
    }
}
```

### Properties

| Property | Description |
| --- | --- |
| [characterCount](TextGenerator-characterCount.md) | The number of characters that have been generated. |
| [characterCountVisible](TextGenerator-characterCountVisible.md) | The number of characters that have been generated and are included in the visible lines. |
| [characters](TextGenerator-characters.md) | Array of generated characters. |
| [fontSizeUsedForBestFit](TextGenerator-fontSizeUsedForBestFit.md) | The size of the font that was found if using best fit mode. |
| [lineCount](TextGenerator-lineCount.md) | Number of text lines generated. |
| [lines](TextGenerator-lines.md) | Information about each generated text line. |
| [rectExtents](TextGenerator-rectExtents.md) | Extents of the generated text in rect format. |
| [vertexCount](TextGenerator-vertexCount.md) | Number of vertices generated. |
| [verts](TextGenerator-verts.md) | Array of generated vertices. |

### Constructors

| Constructor | Description |
| --- | --- |
| [TextGenerator](TextGenerator-ctor.md) | Create a TextGenerator. |

### Public Methods

| Method | Description |
| --- | --- |
| [GetCharacters](TextGenerator.GetCharacters.md) | Populate the given List with UICharInfo. |
| [GetCharactersArray](TextGenerator.GetCharactersArray.md) | Returns the current UICharInfo. |
| [GetLines](TextGenerator.GetLines.md) | Populate the given list with UILineInfo. |
| [GetLinesArray](TextGenerator.GetLinesArray.md) | Returns the current UILineInfo. |
| [GetPreferredHeight](TextGenerator.GetPreferredHeight.md) | Given a string and settings, returns the preferred height for a container that would hold this text. |
| [GetPreferredWidth](TextGenerator.GetPreferredWidth.md) | Given a string and settings, returns the preferred width for a container that would hold this text. |
| [GetVertices](TextGenerator.GetVertices.md) | Populate the given list with generated Vertices. |
| [GetVerticesArray](TextGenerator.GetVerticesArray.md) | Returns the current UIVertex array. |
| [Invalidate](TextGenerator.Invalidate.md) | Mark the text generator as invalid. This will force a full text generation the next time Populate is called. |
| [Populate](TextGenerator.Populate.md) | Will generate the vertices and other data for the given string with the given settings. |
| [PopulateWithErrors](TextGenerator.PopulateWithErrors.md) | Will generate the vertices and other data for the given string with the given settings. |
