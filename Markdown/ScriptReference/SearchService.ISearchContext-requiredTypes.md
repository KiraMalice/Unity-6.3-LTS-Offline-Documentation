---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SearchService.ISearchContext-requiredTypes.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SearchService.ISearchContext-requiredTypes.html"
source_sha256: df17bc0cd1aec208ec7184a4285e01229d6d1f9e79409976c5f285dc4a4a3c86
---

# [ISearchContext](SearchService.ISearchContext.md).requiredTypes

## Declaration

```csharp
public IEnumerable<Type> requiredTypes;
```

### Description

IEnumerable of types that contains the type constraints for this search.

These constraints provide the types of the objects included in the search. This IEnumerable can be null or empty. If it is not empty, but contains null elements, you can find the required type for the search in [ISearchContext.requiredTypeNames](SearchService.ISearchContext-requiredTypeNames.md) instead.
