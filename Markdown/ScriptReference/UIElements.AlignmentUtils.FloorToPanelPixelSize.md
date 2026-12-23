---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.AlignmentUtils.FloorToPanelPixelSize.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.AlignmentUtils.FloorToPanelPixelSize.html"
source_sha256: 469c05c7b4fd0490e5c347cbbc51361b5911f570e94e337ba1d2c2cf44c00ea4
---

# [AlignmentUtils](UIElements.AlignmentUtils.md).FloorToPanelPixelSize

## Declaration

```csharp
public static float FloorToPanelPixelSize(UIElements.VisualElement ve,
float v);
```

### Description

Return the next smaller value representing a whole number of pixels on the target when rendered.

It will only work on visualElements inside a panel.  
  
 Is is used to get dimensions repesenting whole pixels used for layout values, translations or in the generation of the visual Content.
It does not consider the transform of the element and its ancestors.   
  
 This method uses the scaling from [see cref="VisualElement.scaledPixelsPerPoint"/> and uses the same rounding thresholds as the layout engine.
