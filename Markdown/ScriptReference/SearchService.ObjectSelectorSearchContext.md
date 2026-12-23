---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SearchService.ObjectSelectorSearchContext.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SearchService.ObjectSelectorSearchContext.html"
source_sha256: 0bd2c0fdbbda454c53f18369e430cc58224b97b1fe5030f05daf6d9ad0d63933
---

# ObjectSelectorSearchContext

class in
UnityEditor.SearchService

  

Implements interfaces:[ISearchContext](SearchService.ISearchContext.md)

## Declaration

```csharp

```

### Description

A search context implementation for ObjectSelector search engines. All methods that are called on an ObjectSelector search engine, and expect a [ISearchContext](SearchService.ISearchContext.md), receive an object of this type.

### Properties

| Property | Description |
| --- | --- |
| [allowedInstanceIds](SearchService.ObjectSelectorSearchContext-allowedInstanceIds.md) | IEnumerable of integers that contains the instanceIds of objects that the search can include in its results. |
| [currentObject](SearchService.ObjectSelectorSearchContext-currentObject.md) | Identifies the currently selected object. |
| [editedObjects](SearchService.ObjectSelectorSearchContext-editedObjects.md) | When the object selector is opened from an Inspector, this property indicates which objects are currently being edited. |
| [endSessionModes](SearchService.ObjectSelectorSearchContext-endSessionModes.md) | Flags describing the different modes that EndSession is in. |
| [engineScope](SearchService.ObjectSelectorSearchContext-engineScope.md) | An enum that identifies the scope of the current search. This property is automatically set to SearchService.ObjectSelector.EngineScope. |
| [guid](SearchService.ObjectSelectorSearchContext-guid.md) | A unique identifier for this search context. |
| [requiredTypeNames](SearchService.ObjectSelectorSearchContext-requiredTypeNames.md) | An IEnumerable of strings that contains the type name constraints for this search. |
| [requiredTypes](SearchService.ObjectSelectorSearchContext-requiredTypes.md) | An IEnumerable of types that contains the type constraints for this search. |
| [visibleObjects](SearchService.ObjectSelectorSearchContext-visibleObjects.md) | Indicates which categories of objects are visible in the window. For example, GameObjects, Assets, or both. |
