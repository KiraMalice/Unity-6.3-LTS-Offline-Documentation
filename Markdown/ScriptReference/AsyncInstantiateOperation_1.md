---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AsyncInstantiateOperation_1.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AsyncInstantiateOperation_1.html"
source_sha256: 7dd50ec279e2acd662f472fa8a88583e725e4888f52c824e0e504f68796ebc79
---

# AsyncInstantiateOperation<T0>

class in
UnityEngine

/

Inherits from:[AsyncInstantiateOperation](AsyncInstantiateOperation.md)

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Provides a generic method to instantiate operations asynchronously on a UnityEngine.Object.

The operation is returned by Object.InstantiateAsync.

### Properties

| Property | Description |
| --- | --- |
| [Result](AsyncInstantiateOperation_1.Result.md) | If isDone is true, then Result contains instantiated objects of type T. The size of the array is the same as the 'count' argument for the InstantiateAsync method call. |

### Inherited Members

### Properties

| Property | Description |
| --- | --- |
| [Result](AsyncInstantiateOperation.Result.md) | If isDone is true, then Result contains the instantiated objects. The size of the array is the same as the 'count' argument for the InstantiateAsync call. |
| [allowSceneActivation](AsyncOperation-allowSceneActivation.md) | Allows a scene to be activated as soon as it's ready. |
| [isDone](AsyncOperation-isDone.md) | When the value is true, then the operation has finished. Otherwise, the operation is in progress. (Read Only) |
| [priority](AsyncOperation-priority.md) | Integer representing the execution order priority of this AsyncOperation. |
| [progress](AsyncOperation-progress.md) | A floating point value representing the operation's current state of progress toward completion, where 1.0 represents completion. (Read Only) |

### Public Methods

| Method | Description |
| --- | --- |
| [Cancel](AsyncInstantiateOperation.Cancel.md) | Method that cancels all the operations connected to the asynchronous instantiation if the operation is not done yet, that is, where isDone == false. This method deletes all the objects created so far, which are not visible to users while they're not activated, and stops all the internal jobs connected to the operation. |
| [IsWaitingForSceneActivation](AsyncInstantiateOperation.IsWaitingForSceneActivation.md) | This property can be true only if allowSceneActivation is set to false, and if the operation has already completed everything needed for object instantiation except for the main thread integrating the objects and calling their Awake methods. Users can set allowSceneActivation to true to trigger the activation or call the Cancel method to cancel instantiation. |
| [WaitForCompletion](AsyncInstantiateOperation.WaitForCompletion.md) | Blocks the current thread until this operation is done. |

### Static Methods

| Method | Description |
| --- | --- |
| [GetIntegrationTimeMS](AsyncInstantiateOperation.GetIntegrationTimeMS.md) | Gets the target duration allowed per frame to integrate instantiated object operations, in milliseconds. |
| [SetIntegrationTimeMS](AsyncInstantiateOperation.SetIntegrationTimeMS.md) | Sets the target duration allowed per frame to integrate instantiated object operations, in milliseconds. |

### Events

| Event | Description |
| --- | --- |
| [completed](AsyncOperation-completed.md) | Raised when this AsyncOperation operation has completed. |
