---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.MinMaxSlider-movableUssClassName.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.MinMaxSlider-movableUssClassName.html"
source_sha256: 9190dd230ebc0888e92e14b77d042a1f5d7839c57c9bec031b1ffa5f9b06492f
---

# [MinMaxSlider](UIElements.MinMaxSlider.md).movableUssClassName

## Declaration

```csharp
public static string movableUssClassName;
```

### Description

USS class name of the element that is currently controlled by [NavigationMoveEvent](UIElements.NavigationMoveEvent.md).
When a [NavigationSubmitEvent](UIElements.NavigationSubmitEvent.md) is received the slider cycles through the elements in the following order:
1. Minimum thumb.
2. Maximum thumb.
3. Middle bar.
4. None (Default Navigation behavior).
