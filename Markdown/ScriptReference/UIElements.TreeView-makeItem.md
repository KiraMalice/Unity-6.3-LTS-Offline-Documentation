---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.TreeView-makeItem.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.TreeView-makeItem.html"
source_sha256: 502fff72f56ce74f65f6f6047d81d58c71d6fb0c20e589610c65df62a5930174
---

# [TreeView](UIElements.TreeView.md).makeItem

## Declaration

```csharp
public Func<VisualElement> makeItem;
```

### Description

Callback for constructing the VisualElement that is the template for each recycled and re-bound element in the list.

This callback needs to call a function that constructs a blank [VisualElement](UIElements.VisualElement.md) that is
bound to an element from the list.  
  
 The collection view automatically creates enough elements to fill the visible area, and adds more if the area
is expanded. As the user scrolls, the collection view cycles elements in and out as they appear or disappear.  
  
 If this property and bindItem are not set, Unity will either create a PropertyField if bound
to a SerializedProperty, or create an empty label for any other case.
