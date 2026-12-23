---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.VisualElementFocusRing-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.VisualElementFocusRing-ctor.html"
source_sha256: 79cbac769fc555560cfff1d41639fb7bf0fd2d02dd571602aab973c1fb59ac8f
---

# VisualElementFocusRing Constructor

## Declaration

```csharp
public VisualElementFocusRing(UIElements.VisualElement root,
UIElements.VisualElementFocusRing.DefaultFocusOrder dfo);
```

### Parameters

| Parameter | Description |
| --- | --- |
| root | The root of the element tree for which we want to build a focus ring. |
| dfo | Default ordering of the elements in the ring. |

### Description

Constructor.

Navigation will never focus an element that's not a descendent of the root element.
If the root element is not the absolute root of its own visual tree, navigation within the focus ring
will wrap around the root element hierarchy when it would otherwise leave it.
