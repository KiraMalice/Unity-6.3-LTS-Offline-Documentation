---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AsyncInstantiateOperation.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AsyncInstantiateOperation.html"
source_sha256: 0e6fff784791df131f859ffca67a718cb07dc0d5ae9d24199c887e6ec93a8c71
---

# AsyncInstantiateOperation

class in
UnityEngine

/

Inherits from:[AsyncOperation](AsyncOperation.md)

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Asynchronous instantiate operation on UnityEngine.Object type.

The operation is used by Object.InstantiateAsync internally and usually wrapped by AsyncInstantiateOperation<T>.

### Properties

| Property | Description |
| --- | --- |
| [Result](AsyncInstantiateOperation.Result.md) | If isDone is true, then Result contains the instantiated objects. The size of the array is the same as the 'count' argument for the InstantiateAsync call. |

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

### Inherited Members

### Properties

| Property | Description |
| --- | --- |
| [allowSceneActivation](AsyncOperation-allowSceneActivation.md) | Allows a scene to be activated as soon as it's ready. |
| [isDone](AsyncOperation-isDone.md) | When the value is true, then the operation has finished. Otherwise, the operation is in progress. (Read Only) |
| [priority](AsyncOperation-priority.md) | Integer representing the execution order priority of this AsyncOperation. |
| [progress](AsyncOperation-progress.md) | A floating point value representing the operation's current state of progress toward completion, where 1.0 represents completion. (Read Only) |

### Events

| Event | Description |
| --- | --- |
| [completed](AsyncOperation-completed.md) | Raised when this AsyncOperation operation has completed. |
