---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SearchService.ObjectSelectorSearchContext-selectorConstraint.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SearchService.ObjectSelectorSearchContext-selectorConstraint.html"
source_sha256: bc887d06af1de3c03f3d0eed1671e1cdcd6295069efa95442c02ca1da6d4f167
---

**Removed**

# [ObjectSelectorSearchContext](SearchService.ObjectSelectorSearchContext.md).selectorConstraint

## Declaration

```csharp
Obsolete 

public Func<ObjectSelectorTargetInfo,Object[],ObjectSelectorSearchContext,bool> selectorConstraint;
```

### Description

A function that, when called, indicates whether the object selector should show an item.

This function handles the dynamic constraints introduced by the SearchService.ObjectSelectorHandlerAttribute. It receives the information of the object to display, the current search context, and the array of edited objects, which can be taken from SearchService.ObjectSelector.SearchContext.editedObjects. It returns a boolean that indicates whether or not the object can be displayed.  
  
Additional resources: ObjectSelectorTargetInfo.
