---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.VisualElement.Hierarchy.RemoveAt.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.VisualElement.Hierarchy.RemoveAt.html"
source_sha256: cc5c5a0951e6c2170686a8011f6a145ac39e855997bb8e9ca956e1337f6908a1
---

# [VisualElement.Hierarchy](UIElements.VisualElement.Hierarchy.md).RemoveAt

## Declaration

```csharp
public void RemoveAt(int index);
```

### Description

Removes a child, at the provided index, from the contentContainer of the current element.

Removes the element from both the child list and the layout list. This also releases the rendering data of the element at the index
and its descendants. As a result, this is an O(n) operation where n is the total number of
descendants.
  
  
If the index is out of range, an exception will be thrown.
  
  
**Note**: Avoid removing an element during a layout pass to prevent invalid operation exceptions and potential side effects.
