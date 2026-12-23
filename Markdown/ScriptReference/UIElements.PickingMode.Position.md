---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.PickingMode.Position.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.PickingMode.Position.html"
source_sha256: 337e9ad9e51b219ede5e816575779c6e1693e6611519c0a2d0ede90cd4f276a9
---

# [PickingMode](UIElements.PickingMode.md).Position

## Declaration

```csharp

```

### Description

Picking enabled. Performs picking based on the position rectangle.

This is the default Value.  
  
 In the VisualElement tree hierarchy, the picking process works in reverse order to rendering:
it starts with the front-most elements and proceeds step by step toward background elements.
Thus, the child elements are picked before parents, and the sibling elements further down the list are
picked before their predecessors.
