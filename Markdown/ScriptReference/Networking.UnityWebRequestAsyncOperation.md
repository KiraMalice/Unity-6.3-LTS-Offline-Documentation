---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Networking.UnityWebRequestAsyncOperation.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Networking.UnityWebRequestAsyncOperation.html"
source_sha256: 1b301c44234bfa4a7c92bbc1236df16ce3917c1611e8bd9c0f8a2eaae968d3fb
---

# UnityWebRequestAsyncOperation

class in
UnityEngine.Networking

/

Inherits from:[AsyncOperation](AsyncOperation.md)

/

Implemented in:[UnityEngine.UnityWebRequestModule](UnityEngine.UnityWebRequestModule.md)

## Declaration

```csharp

```

### Description

Asynchronous operation object returned from [UnityWebRequest.SendWebRequest](Networking.UnityWebRequest.SendWebRequest.md)().  
  
You can yield until it continues, register an event handler with [AsyncOperation.completed](AsyncOperation-completed.md), or manually check whether it's done ([AsyncOperation.isDone](AsyncOperation-isDone.md)) or progress ([AsyncOperation.progress](AsyncOperation-progress.md)).

### Properties

| Property | Description |
| --- | --- |
| [webRequest](Networking.UnityWebRequestAsyncOperation-webRequest.md) | Returns the associated UnityWebRequest that created the operation. |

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
