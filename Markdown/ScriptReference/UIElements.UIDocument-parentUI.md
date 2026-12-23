---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.UIDocument-parentUI.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.UIDocument-parentUI.html"
source_sha256: 9b40558bfae094e30465f9d58a42f0e7bae36c78fed9d8ec88eeefcdfad7e4b6
---

# [UIDocument](UIElements.UIDocument.md).parentUI

## Declaration

```csharp
public UIElements.UIDocument parentUI;
```

### Description

If the GameObject that this UIDocument component is attached to has a parent GameObject, and
that parent GameObject also has a UIDocument component attached to it, this value is set to
the parent GameObject's UIDocument component automatically.

If a UIDocument has a parent, you cannot add it directly to a panel (PanelSettings). Unity adds it to
the parent's root visual element instead.  
  
 The advantage of placing UIDocument GameObjects under other UIDocument GameObjects is that you can
have many UIDocuments all drawing in the same panel (rootVisualElement) and therefore able to batch
together. A typical example is rendering health bars on top of characters, which would be more expensive to
render in their separate panels (and batches) compared to combining them to a single panel, one batch.
