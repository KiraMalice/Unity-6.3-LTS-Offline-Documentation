---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.TextInputBaseField_1.MeasureTextSize.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.TextInputBaseField_1.MeasureTextSize.html"
source_sha256: 9fffd7968ee1c36089f16d160328b359588873f1b0c27274e3741f5231bacf05
---

# [TextInputBaseField<T0>](UIElements.TextInputBaseField_1.md).MeasureTextSize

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

Computes the size needed to display a text string based on element style values such as font, font-size, and word-wrap.
