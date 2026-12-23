---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ResourceRequest.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ResourceRequest.html"
source_sha256: 61f483d2f3a56993934964e444e895a1061611a60a50f56b230091e39a794264
---

# ResourceRequest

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

Asynchronous load request from the Resources bundle.

Additional resources: [Resources.LoadAsync](Resources.LoadAsync.md), [AsyncOperation](AsyncOperation.md).

### Properties

| Property | Description |
| --- | --- |
| [asset](ResourceRequest-asset.md) | Asset object being loaded (Read Only). |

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
