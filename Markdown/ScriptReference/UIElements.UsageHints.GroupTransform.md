---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.UsageHints.GroupTransform.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.UsageHints.GroupTransform.html"
source_sha256: bf0bb1e064063f505ca8024bcab63f704a18a7bc08752b3b5719ab614dbe20c4
---

# [UsageHints](UIElements.UsageHints.md).GroupTransform

## Declaration

```csharp

```

### Description

Optimizes rendering of a [VisualElement](UIElements.VisualElement.md) that changes its transformation and position
frequently, and has many descendants that have their hints set to DynamicTransform.

This option is similar to DynamicTransform in that it allows GPU transformation of the vertices of
the descendants. However it breaks the batch, and adds an extra draw call. The purpose of this hint is to
avoid having to update the stored matrix of many elements that have DynamicTransform set
when a common ancestor changes its transformation or position. In other words, this is an optimisation for
DynamicTransform.  
  
An example use case is that in Shader Graph, you can
set individual nodes with DynamicTransform, and set the ancestor
panner/zoomer with `GroupTransform`, so that when you pan/zoom, you avoid the
need to update hundreds of dynamic transforms.  
  
**Note**: Don't use both DynamicTransform and GroupTransform at the same time on a single VisualElement.
