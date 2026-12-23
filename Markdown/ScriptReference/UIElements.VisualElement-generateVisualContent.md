---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.VisualElement-generateVisualContent.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.VisualElement-generateVisualContent.html"
source_sha256: 840d73d3cf9f8ed485121f5b74ead8d0cfe8f3a3a237bb759543dbe8607cf8c0
---

# [VisualElement](UIElements.VisualElement.md).generateVisualContent

## Declaration

```csharp
public Action<MeshGenerationContext> generateVisualContent;
```

### Description

Delegate function to generate the visual content of a visual element.

Use this delegate to generate custom geometry in the content region of the [VisualElement](UIElements.VisualElement.md).
You can use the [MeshGenerationContext.painter2D](UIElements.MeshGenerationContext-painter2D.md) object to generate visual content,
or use the [MeshGenerationContext.Allocate](UIElements.MeshGenerationContext.Allocate.md) method to manually allocate a mesh and then fill in the vertices and indices.
  
  
This delegate is called during the initial creation of the [VisualElement](UIElements.VisualElement.md) and whenever a repaint is needed.
This delegate isn't called on every frame refresh. To force a repaint, call [VisualElement.MarkDirtyRepaint](UIElements.VisualElement.MarkDirtyRepaint.md).
  
  
**Note**: When you execute code in a handler to this delegate, don't update any property of the [VisualElement](UIElements.VisualElement.md), as this can
alter the generated content and cause unwanted side effects, such as lagging or missed updates. To avoid this, treat the [VisualElement](UIElements.VisualElement.md)
as read-only within the delegate.
  
  
Additional resources: [MeshGenerationContext](UIElements.MeshGenerationContext.md)
