---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.BaseSlider_1-movableUssClassName.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.BaseSlider_1-movableUssClassName.html"
source_sha256: 634ce908ba18ea6a942bedb56e39274b347352b077c406f83e89ceb0cdc9e9bb
---

# [BaseSlider<T0>](UIElements.BaseSlider_1.md).movableUssClassName

## Declaration

```csharp
public static string movableUssClassName;
```

### Description

USS class name on the dragger that indicates it is currently controlled by [NavigationMoveEvent](UIElements.NavigationMoveEvent.md).
When the slider detects move events aligned with the slider's direction, it adjusts the slider's value.
If it detects a navigation submit event, it removes the style, causing all navigation events to revert to their default behavior.
A second navigation submit event re-applies the style to the dragger and restores the previous customized behavior.
