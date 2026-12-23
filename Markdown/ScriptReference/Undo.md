---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Undo.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Undo.html"
source_sha256: 931214051e581a1b68d565089265d4170914096dab7d34bbcc894c070c652227
---

# Undo

class in
UnityEditor

## Declaration

```csharp

```

### Description

Lets you register undo operations on specific objects you are about to perform changes on.

The Undo system stores delta changes in the undo stack.  
  
Undo operations automatically combine together based on events. For example, mouse down events split undo groups. Grouped undo operations appear and work as a single undo. To control grouping manually, use [Undo.IncrementCurrentGroup](Undo.IncrementCurrentGroup.md).  
  
By default, the name shown in the UI is selected from the actions from the group using a hardcoded ordering of the different kinds of actions. To manually set the name, use [Undo.SetCurrentGroupName](Undo.SetCurrentGroupName.md).  
  
Undo operations store either per property or per object state. They scale well with any Scene size.  
  
The most important operations are outlined below:  
  
Modify object properties:  
`Undo.RecordObject (myGameObject.transform, "Zero Transform Position");`  
`myGameObject.transform.position = Vector3.zero;`  
  
Add a component:  
`Undo.AddComponent<Rigidbody>(myGameObject);`  
  
Create a new GameObject:  
`var go = new GameObject();`  
`Undo.RegisterCreatedObjectUndo (go, "Created go");`  
  
Destroy a GameObject or component:  
`Undo.DestroyObjectImmediate (myGameObject);`  
  
Change transform parenting:  
`Undo.SetTransformParent (myGameObject.transform, newTransformParent, "Set new parent");`

### Static Properties

| Property | Description |
| --- | --- |
| [isProcessing](Undo-isProcessing.md) | Returns true if the editor is currently processing undo or redo operations, false otherwise. |
| [postprocessModifications](Undo-postprocessModifications.md) | Callback that is triggered whenever a new set of property modifications is created. |
| [undoRedoEvent](Undo-undoRedoEvent.md) | Callback that is triggered after any undo or redo event. |
| [undoRedoPerformed](Undo-undoRedoPerformed.md) | Callback that is triggered after an undo or a redo was executed. |
| [willFlushUndoRecord](Undo-willFlushUndoRecord.md) | Invoked before the Undo system performs a flush. |

### Static Methods

| Method | Description |
| --- | --- |
| [AddComponent](Undo.AddComponent.md) | Adds a component to the game object and registers an undo operation for this action. |
| [ClearAll](Undo.ClearAll.md) | Removes all undo and redo operations from respectively the undo and redo stacks. |
| [ClearUndo](Undo.ClearUndo.md) | Removes all Undo operation for the identifier object registered using Undo.RegisterCompleteObjectUndo from the undo stack. |
| [CollapseUndoOperations](Undo.CollapseUndoOperations.md) | Collapses all undo operations down to group index together into one step. |
| [DestroyObjectImmediate](Undo.DestroyObjectImmediate.md) | Destroys the object and records an undo operation so that it can be recreated. |
| [FlushUndoRecordObjects](Undo.FlushUndoRecordObjects.md) | Ensure objects recorded using RecordObject or RecordObjects are registered as an undoable action. In most cases there is no reason to invoke FlushUndoRecordObjects since it's automatically done right after mouse-up and certain other events that conventionally marks the end of an action. |
| [GetCurrentGroup](Undo.GetCurrentGroup.md) | Unity automatically groups undo operations by the current group index. |
| [GetCurrentGroupName](Undo.GetCurrentGroupName.md) | Get the name that will be shown in the UI for the current undo group. |
| [IncrementCurrentGroup](Undo.IncrementCurrentGroup.md) | Unity automatically groups undo operations by the current group index. |
| [MoveGameObjectToScene](Undo.MoveGameObjectToScene.md) | Move a GameObject from its current Scene to a new Scene. It is required that the GameObject is at the root of its current Scene. |
| [PerformRedo](Undo.PerformRedo.md) | Perform an Redo operation. |
| [PerformUndo](Undo.PerformUndo.md) | Perform an Undo operation. |
| [RecordObject](Undo.RecordObject.md) | Records any changes done on the object after the RecordObject function. |
| [RecordObjects](Undo.RecordObjects.md) | Records multiple undoable objects in a single call. This is the same as calling Undo.RecordObject multiple times. |
| [RegisterChildrenOrderUndo](Undo.RegisterChildrenOrderUndo.md) | Stores a copy of the order of the object's children on the undo stack. |
| [RegisterCompleteObjectUndo](Undo.RegisterCompleteObjectUndo.md) | Stores a copy of the object states on the undo stack. |
| [RegisterCreatedObjectUndo](Undo.RegisterCreatedObjectUndo.md) | Registers an undo operation to undo the creation of an object. |
| [RegisterFullObjectHierarchyUndo](Undo.RegisterFullObjectHierarchyUndo.md) | Copy the states of a hierarchy of objects onto the undo stack. |
| [RegisterImporterUndo](Undo.RegisterImporterUndo.md) | Copies the state of the importer for the given asset path. |
| [RevertAllDownToGroup](Undo.RevertAllDownToGroup.md) | Performs all undo operations up to the group index without storing a redo operation in the process. |
| [RevertAllInCurrentGroup](Undo.RevertAllInCurrentGroup.md) | Performs the last undo operation but does not record a redo operation. |
| [SetCurrentGroupName](Undo.SetCurrentGroupName.md) | Set the name of the current undo group. |
| [SetSiblingIndex](Undo.SetSiblingIndex.md) | Sets the sibling index of transform and records an undo operation. |
| [SetTransformParent](Undo.SetTransformParent.md) | Sets the parent of transform to the new parent and records an undo operation. |

### Delegates

| Delegate | Description |
| --- | --- |
| [PostprocessModifications](Undo.PostprocessModifications.md) | Delegate used for postprocessModifications. |
| [UndoRedoCallback](Undo.UndoRedoCallback.md) | Delegate used for undoRedoPerformed. |
| [UndoRedoEventCallback](Undo.UndoRedoEventCallback.md) | Delegate used for undoRedoEvent. |
| [WillFlushUndoRecord](Undo.WillFlushUndoRecord.md) | Delegate used for willFlushUndoRecord. |
