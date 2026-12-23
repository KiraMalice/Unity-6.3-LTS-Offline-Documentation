---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Hierarchy.HierarchyNodeTypeHandlerBase.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Hierarchy.HierarchyNodeTypeHandlerBase.html"
source_sha256: 4f304a787065426a5a6bda3eee9b60c4f43a417b2bd70d7e6c6015e862ff5ed0
---

# HierarchyNodeTypeHandlerBase

class in
Unity.Hierarchy

/

Implemented in:[UnityEngine.HierarchyCoreModule](UnityEngine.HierarchyCoreModule.md)

## Declaration

```csharp

```

### Description

Provides a base class for hierarchy node type handlers.

### Properties

| Property | Description |
| --- | --- |
| [CommandList](Unity.Hierarchy.HierarchyNodeTypeHandlerBase.CommandList.md) | Get the HierarchyCommandList associated with this handler. |
| [Hierarchy](Unity.Hierarchy.HierarchyNodeTypeHandlerBase.Hierarchy.md) | Get the Hierarchy owning this handler. |

### Public Methods

| Method | Description |
| --- | --- |
| [Dispose](Unity.Hierarchy.HierarchyNodeTypeHandlerBase.Dispose.md) | Disposes this hierarchy node type handler to free up resources in the derived class. |
| [GetDefaultNodeFlags](Unity.Hierarchy.HierarchyNodeTypeHandlerBase.GetDefaultNodeFlags.md) | Get the default value used to initialize a hierarchy node flags. |
| [GetNodeHashCode](Unity.Hierarchy.HierarchyNodeTypeHandlerBase.GetNodeHashCode.md) | Gets the hash code for the specified hierarchy node. |
| [GetNodeType](Unity.Hierarchy.HierarchyNodeTypeHandlerBase.GetNodeType.md) | Retrieves the hierarchy node type for this hierarchy node type handler. |
| [GetNodeTypeName](Unity.Hierarchy.HierarchyNodeTypeHandlerBase.GetNodeTypeName.md) | Get the type name of this hierarchy node type handler. |
| [SearchMatch](Unity.Hierarchy.HierarchyNodeTypeHandlerBase.SearchMatch.md) | Determines if a node matches the search query. |

### Protected Methods

| Method | Description |
| --- | --- |
| [Initialize](Unity.Hierarchy.HierarchyNodeTypeHandlerBase.Initialize.md) | Initializes this hierarchy node type handler. |
| [SearchBegin](Unity.Hierarchy.HierarchyNodeTypeHandlerBase.SearchBegin.md) | Called when a new search query begins. |
| [SearchEnd](Unity.Hierarchy.HierarchyNodeTypeHandlerBase.SearchEnd.md) | Called when a search query ends. |
| [ViewModelPostUpdate](Unity.Hierarchy.HierarchyNodeTypeHandlerBase.ViewModelPostUpdate.md) | Called after the HierarchyViewModel finishes being updated. |
