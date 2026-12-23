---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.AlignmentUtils.RoundToPanelPixelSize.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.AlignmentUtils.RoundToPanelPixelSize.html"
source_sha256: ebacaf71a55f717c893a2978222f7e7db35457be8824d548612b68863d3ad28b
---

# [AlignmentUtils](UIElements.AlignmentUtils.md).RoundToPanelPixelSize

## Declaration

```csharp
public static float RoundToPanelPixelSize(UIElements.VisualElement ve,
float v);
```

### Description

Round the value so that it is a whole number of pixels on the target when rendered.

It will only work on visualElements inside a panel.  
  
 Is is used to get dimensions repesenting whole pixels used for layout values, translations or in the generation of the visual Content.
It does not consider the transform of the element and its ancestors.   
  
 This method uses the scaling from [see cref="VisualElement.scaledPixelsPerPoint"/> and uses the same rounding thresholds as the layout engine.
