---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.TextElement.MeasureTextSize.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.TextElement.MeasureTextSize.html"
source_sha256: 56358165c1428909f609ce90efdb84af388b0a7286347db8d9669d90e562bb59
---

# [TextElement](UIElements.TextElement.md).MeasureTextSize

## Declaration

```csharp
public Vector2 MeasureTextSize(string textToMeasure,
float width,
UIElements.VisualElement.MeasureMode widthMode,
float height,
UIElements.VisualElement.MeasureMode heightMode);
```

### Parameters

| Parameter | Description |
| --- | --- |
| textToMeasure | The text to measure. |
| width | Suggested width. Can be zero. |
| widthMode | Width restrictions. |
| height | Suggested height. |
| heightMode | Height restrictions. |

### Returns

**Vector2**
The horizontal and vertical size needed to display the text string.

### Description

Computes the size needed to display a text string based on element style values such as font, font-size, word-wrap, and so on.

---

## Declaration

```csharp

```

### Parameters

| Parameter | Description |
| --- | --- |
| textToMeasure | The text to measure. |
| width | Suggested width. Can be zero. |
| widthMode | Width restrictions. |
| height | Suggested height. |
| heightMode | Height restrictions. |
| fontsize | Optional parameter that override the fontSize that would be applied on the visualElement. |

### Returns

**void**
The horizontal and vertical size needed to display the text string.

### Description

Computes the size needed to display a text string based on element style values such as font, font-size, word-wrap, and so on.
