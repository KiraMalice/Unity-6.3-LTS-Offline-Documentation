---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.ListView-makeItem.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.ListView-makeItem.html"
source_sha256: 7b50a5db2baf029ca46a8cea7e25b74872e504f99dfbb5cb31bf77bf1785a8d3
---

# [ListView](UIElements.ListView.md).makeItem

## Declaration

```csharp
public Func<VisualElement> makeItem;
```

### Description

Callback for constructing the VisualElement that is the template for each recycled and re-bound element in the list.

This callback needs to call a function that constructs a blank [VisualElement](UIElements.VisualElement.md) that is
bound to an element from the list.  
  
 The BaseVerticalCollectionView automatically creates enough elements to fill the visible area, and adds more if the area
is expanded. As the user scrolls, the BaseVerticalCollectionView cycles elements in and out as they appear or disappear.  
  
 If this property and bindItem are not set, Unity will either create a PropertyField if bound
to a SerializedProperty, or create an empty label for any other case.
