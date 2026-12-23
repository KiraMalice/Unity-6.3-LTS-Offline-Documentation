---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SearchService.ProjectSearchContext-requiredTypes.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SearchService.ProjectSearchContext-requiredTypes.html"
source_sha256: fa6b45846af58957d0df23b58e3f4818c655a7d342d026a142a82165e4fe636d
---

# [ProjectSearchContext](SearchService.ProjectSearchContext.md).requiredTypes

## Declaration

```csharp
public IEnumerable<Type> requiredTypes;
```

### Description

An IEnumerable of types that contains the type constraints for this search.

This IEnumerable can be null or empty. If it is not empty, but contains null values, you can find the required type for the search in the SearchService.Project.SearchContext.requiredTypeNames IEnumerable instead. Both IEnumerables contain the same number of elements, and map to each other one-to-one.
