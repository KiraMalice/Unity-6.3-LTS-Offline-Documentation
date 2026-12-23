---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ObjectChangeEventStream.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ObjectChangeEventStream.html"
source_sha256: 299e71d18b1519d1a8c68e55d75a109867b18116ceee4ea834f56893d432588b
---

# ObjectChangeEventStream

struct in
UnityEditor

## Declaration

```csharp

```

### Description

Represents a stream of events that describes the changes applied to objects in memory over the course of a frame.

### Properties

| Property | Description |
| --- | --- |
| [isCreated](ObjectChangeEventStream-isCreated.md) | Indicates whether the ObjectChangeEventStream has an allocated memory buffer. |
| [length](ObjectChangeEventStream-length.md) | The number of events in the stream. |

### Public Methods

| Method | Description |
| --- | --- |
| [Clone](ObjectChangeEventStream.Clone.md) | Creates a copy of this stream with the specified allocator. |
| [Dispose](ObjectChangeEventStream.Dispose.md) | Releases the memory associated with this stream. |
| [GetChangeAssetObjectPropertiesEvent](ObjectChangeEventStream.GetChangeAssetObjectPropertiesEvent.md) | Retrieves the event data at the given index as a ChangeAssetObjectPropertiesEventArgs. Throws an exception if the event type requested does not match the event stored in the stream. |
| [GetChangeChildrenOrderEvent](ObjectChangeEventStream.GetChangeChildrenOrderEvent.md) | Retrieves the event data at the given index as a ChangeChildrenOrderEventArgs. Throws an exception if the event type requested does not match the event stored in the stream. |
| [GetChangeGameObjectOrComponentPropertiesEvent](ObjectChangeEventStream.GetChangeGameObjectOrComponentPropertiesEvent.md) | Retrieves the event data at the given index as a ChangeAssetObjectPropertiesEventArgs. Throws an exception if the event type requested does not match the event stored in the stream. |
| [GetChangeGameObjectParentEvent](ObjectChangeEventStream.GetChangeGameObjectParentEvent.md) | Retrieves the event data at the given index as a ChangeGameObjectParentEventArgs. Throws an exception if the event type requested does not match the event stored in the stream. |
| [GetChangeGameObjectStructureEvent](ObjectChangeEventStream.GetChangeGameObjectStructureEvent.md) | Retrieves the event data at the given index as a ChangeGameObjectStructureEventArgs. Throws an exception if the event type requested does not match the event stored in the stream. |
| [GetChangeGameObjectStructureHierarchyEvent](ObjectChangeEventStream.GetChangeGameObjectStructureHierarchyEvent.md) | Retrieves the event data at the given index as a ChangeGameObjectStructureHierarchyEventArgs. Throws an exception if the event type requested does not match the event stored in the stream. |
| [GetChangeRootOrderEvent](ObjectChangeEventStream.GetChangeRootOrderEvent.md) | Retrieves the event data at the given index as a ChangeRootOrderEventArgs. Throws an exception if the event type requested does not match the event stored in the stream. |
| [GetChangeSceneEvent](ObjectChangeEventStream.GetChangeSceneEvent.md) | Retrieves the event data at the given index as a ChangeSceneEventArgs. Throws an exception if the event type requested does not match the event stored in the stream. |
| [GetCreateAssetObjectEvent](ObjectChangeEventStream.GetCreateAssetObjectEvent.md) | Retrieves the event data at the given index as a CreateAssetObjectEventArgs. Throws an exception if the event type requested does not match the event stored in the stream. |
| [GetCreateGameObjectHierarchyEvent](ObjectChangeEventStream.GetCreateGameObjectHierarchyEvent.md) | Retrieves the event data at the given index as a CreateGameObjectHierarchyEventArgs. Throws an exception if the event type requested does not match the event stored in the stream. |
| [GetDestroyAssetObjectEvent](ObjectChangeEventStream.GetDestroyAssetObjectEvent.md) | Retrieves the event data at the given index as a DestroyAssetObjectEventArgs. Throws an exception if the event type requested does not match the event stored in the stream. |
| [GetDestroyGameObjectHierarchyEvent](ObjectChangeEventStream.GetDestroyGameObjectHierarchyEvent.md) | Retrieves the event data at the given index as a DestroyGameObjectHierarchyEventArgs. Throws an exception if the event type requested does not match the event stored in the stream. |
| [GetEventType](ObjectChangeEventStream.GetEventType.md) | Returns the type of the event at the specified index. |
| [GetUpdatePrefabInstancesEvent](ObjectChangeEventStream.GetUpdatePrefabInstancesEvent.md) | Retrieves the event data at the given index as a UpdatePrefabInstancesEventArgs. Throws an exception if the event type requested does not match the event stored in the stream. |
