---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.VisualElement.RemoveAt.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.VisualElement.RemoveAt.html"
source_sha256: e0f0ec12af311e6437acb2c65108ef74f60cfa0301f4fa6cc253d6ed93e644d1
---

# [VisualElement](UIElements.VisualElement.md).RemoveAt

## Declaration

```csharp
public void RemoveAt(int index);
```

### Description

Removes a child, at the provided index, from the list of children of the current element.

Removes the element from both the child list and the layout list. This also removes and invalidates the rendering data of the element at the index
and its descendants. As a result, this is an O(n) operation where n is the total number of
descendants.
  
  
If the index is out of range, it throws an exception.
  
  
**Note**: Avoid removing an element during a layout pass to prevent invalid operation exceptions and potential side effects.
