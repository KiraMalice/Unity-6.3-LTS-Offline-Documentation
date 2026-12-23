---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SearchService.ProjectSearchContext.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SearchService.ProjectSearchContext.html"
source_sha256: 56fc797c6077e6f94c60bae56422edd680cb9f3c7b6e326eecab642cc38895d0
---

# ProjectSearchContext

class in
UnityEditor.SearchService

  

Implements interfaces:[ISearchContext](SearchService.ISearchContext.md)

## Declaration

```csharp

```

### Description

A search context implementation for Project search engines. All methods that are called on a Project search engine, and expect a [ISearchContext](SearchService.ISearchContext.md), receive an object of this type.

### Properties

| Property | Description |
| --- | --- |
| [engineScope](SearchService.ProjectSearchContext-engineScope.md) | An enum that identifies the scope of the current search. This property is automatically set to SearchService.Project.EngineScope. |
| [guid](SearchService.ProjectSearchContext-guid.md) | A unique identifier for this search context. |
| [requiredTypeNames](SearchService.ProjectSearchContext-requiredTypeNames.md) | An IEnumerable of strings that contains the type name constraints for this search. |
| [requiredTypes](SearchService.ProjectSearchContext-requiredTypes.md) | An IEnumerable of types that contains the type constraints for this search. |
