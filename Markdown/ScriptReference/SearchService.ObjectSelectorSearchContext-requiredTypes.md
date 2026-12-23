---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SearchService.ObjectSelectorSearchContext-requiredTypes.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SearchService.ObjectSelectorSearchContext-requiredTypes.html"
source_sha256: d18a86e2b5a00f41052664e8fdaecc24c84762740dd6d3fc3ff8c301cdb7abb7
---

# [ObjectSelectorSearchContext](SearchService.ObjectSelectorSearchContext.md).requiredTypes

## Declaration

```csharp
public IEnumerable<Type> requiredTypes;
```

### Description

An IEnumerable of types that contains the type constraints for this search.

If this IEnumerable contains null values, you can find the required type for the search in the SearchService.ObjectSelector.SearchContext.requiredTypeNames IEnumerable instead. Both IEnumerables contain the same number of elements, and map to each other one-to-one.
