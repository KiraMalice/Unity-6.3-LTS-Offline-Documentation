---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.VisualElement-parent.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.VisualElement-parent.html"
source_sha256: a7ea077caf1f32080f89ed14282b18f84a64eb18f5cec5ba643d0b50030ccf18
---

# [VisualElement](UIElements.VisualElement.md).parent

## Declaration

```csharp
public UIElements.VisualElement parent;
```

### Description

The parent of this VisualElement.

Unlike the Hierarchy.parent property, this property reflects for logical hierarchy.
For example, if you add an element to a [ScrollView](UIElements.ScrollView.md), the logical parent of this element is
the ScrollView itself, whereas the physical parent returned by the Hierarchy.parent property
returns a child of [ScrollView](UIElements.ScrollView.md) which acts as the parent of your element.
