---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ObjectChangeEventStream.Builder.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ObjectChangeEventStream.Builder.html"
source_sha256: 869de8a04c6d3c55eab9fba520d9f9ed75d41b7d345b4a02a9bf8b7427330015
---

# Builder

struct in
UnityEditor

## Declaration

```csharp

```

### Description

Provides a way to construct an instance of [ObjectChangeEventStream](ObjectChangeEventStream.md).

### Properties

| Property | Description |
| --- | --- |
| [eventCount](ObjectChangeEventStream.Builder-eventCount.md) | The number of events that have been recorded in this instance so far. |

### Constructors

| Constructor | Description |
| --- | --- |
| [ObjectChangeEventStream.Builder](ObjectChangeEventStream.Builder-ctor.md) | Constructs a new instance. |

### Public Methods

| Method | Description |
| --- | --- |
| [Dispose](ObjectChangeEventStream.Builder.Dispose.md) | Releases the memory associated with this instance. |
| [PushChangeAssetObjectPropertiesEvent](ObjectChangeEventStream.Builder.PushChangeAssetObjectPropertiesEvent.md) | Adds an ChangeAssetObjectPropertiesEventArgs to the end of the stream. |
| [PushChangeGameObjectOrComponentPropertiesEvent](ObjectChangeEventStream.Builder.PushChangeGameObjectOrComponentPropertiesEvent.md) | Adds an ChangeGameObjectOrComponentPropertiesEventArgs to the end of the stream. |
| [PushChangeGameObjectParentEvent](ObjectChangeEventStream.Builder.PushChangeGameObjectParentEvent.md) | Adds an ChangeGameObjectParentEventArgs to the end of the stream. |
| [PushChangeGameObjectStructureEvent](ObjectChangeEventStream.Builder.PushChangeGameObjectStructureEvent.md) | Adds an ChangeGameObjectStructureEventArgs to the end of the stream. |
| [PushChangeGameObjectStructureHierarchyEvent](ObjectChangeEventStream.Builder.PushChangeGameObjectStructureHierarchyEvent.md) | Adds an ChangeGameObjectStructureHierarchyEventArgs to the end of the stream. |
| [PushChangeSceneEvent](ObjectChangeEventStream.Builder.PushChangeSceneEvent.md) | Adds an ChangeSceneEventArgs to the end of the stream. |
| [PushCreateAssetObjectEvent](ObjectChangeEventStream.Builder.PushCreateAssetObjectEvent.md) | Adds an CreateAssetObjectEventArgs to the end of the stream. |
| [PushCreateGameObjectHierarchyEvent](ObjectChangeEventStream.Builder.PushCreateGameObjectHierarchyEvent.md) | Adds an CreateGameObjectHierarchyEventArgs to the end of the stream. |
| [PushDestroyAssetObjectEvent](ObjectChangeEventStream.Builder.PushDestroyAssetObjectEvent.md) | Adds an DestroyAssetObjectEventArgs to the end of the stream. |
| [PushDestroyGameObjectHierarchyEvent](ObjectChangeEventStream.Builder.PushDestroyGameObjectHierarchyEvent.md) | Adds an DestroyGameObjectHierarchyEventArgs to the end of the stream. |
| [PushUpdatePrefabInstancesEvent](ObjectChangeEventStream.Builder.PushUpdatePrefabInstancesEvent.md) | Adds an UpdatePrefabInstancesEventArgs to the end of the stream. |
| [ToStream](ObjectChangeEventStream.Builder.ToStream.md) | Copies the data collected in this instance into a new ObjectChangeEventStream instance. |
