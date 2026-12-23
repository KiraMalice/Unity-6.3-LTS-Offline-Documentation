---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SearchService.SceneSearchContext-requiredTypes.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SearchService.SceneSearchContext-requiredTypes.html"
source_sha256: 285bcc1ee42067f008acf9067f1dad5cf0d444a0bb53cde10c8621744dcc401f
---

# [SceneSearchContext](SearchService.SceneSearchContext.md).requiredTypes

## Declaration

```csharp
public IEnumerable<Type> requiredTypes;
```

### Description

An IEnumerable of types that contains the type constraints for this search.

This IEnumerable can be null or empty. If it is not empty, but contains null values, you can find the required type for the search in the SearchService.Scene.SearchContext.requiredTypeNames IEnumerable instead. Both IEnumerables contain the same number of elements, and map to each other one-to-one.
