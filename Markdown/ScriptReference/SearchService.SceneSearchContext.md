---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SearchService.SceneSearchContext.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SearchService.SceneSearchContext.html"
source_sha256: 66d2500c617b1986dc313e5ba3565a3b5b2ff078541752155ec262d7325dd944
---

# SceneSearchContext

class in
UnityEditor.SearchService

  

Implements interfaces:[ISearchContext](SearchService.ISearchContext.md)

## Declaration

```csharp

```

### Description

A search context implementation for Scene search engines. All methods that are called on a Scene search engine, and expect a [ISearchContext](SearchService.ISearchContext.md), receive an object of this type.

### Properties

| Property | Description |
| --- | --- |
| [engineScope](SearchService.SceneSearchContext-engineScope.md) | An enum that identifies the scope of the current search. This property is automatically set to SearchService.Scene.EngineScope. |
| [guid](SearchService.SceneSearchContext-guid.md) | A unique identifier for this search context. |
| [requiredTypeNames](SearchService.SceneSearchContext-requiredTypeNames.md) | An IEnumerable of strings that contains the type name constraints for this search. |
| [requiredTypes](SearchService.SceneSearchContext-requiredTypes.md) | An IEnumerable of types that contains the type constraints for this search. |
| [rootIterator](SearchService.SceneSearchContext-rootIterator.md) | The root HierarchyIterator on which the search is started. |
