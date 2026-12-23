---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.AlignmentUtils.CeilToPanelPixelSize.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.AlignmentUtils.CeilToPanelPixelSize.html"
source_sha256: e1093a5e4712af4bf8ed4fce9325031a6b4a83598acd0eaa52c178c43071f06d
---

# [AlignmentUtils](UIElements.AlignmentUtils.md).CeilToPanelPixelSize

## Declaration

```csharp
public static float CeilToPanelPixelSize(UIElements.VisualElement ve,
float v);
```

### Description

Return the next larger value representing a whole number of pixels on the target when rendered.

It will only work on visualElements inside a panel.  
  
 Is is used to get dimensions repesenting whole pixels used for layout values, translations or in the generation of the visual Content.
It does not consider the transform of the element and its ancestors.   
  
 This method uses the scaling from [see cref="VisualElement.scaledPixelsPerPoint"/> and uses the same rounding thresholds as the layout engine.
