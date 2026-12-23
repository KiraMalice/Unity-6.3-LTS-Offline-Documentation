---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetBundleUnloadOperation.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetBundleUnloadOperation.html"
source_sha256: 885a55465fe0a33a62fa511d9d858d92f0396f4f6943bbac04adae71b9b97edf
---

# AssetBundleUnloadOperation

class in
UnityEngine

/

Inherits from:[AsyncOperation](AsyncOperation.md)

/

Implemented in:[UnityEngine.AssetBundleModule](UnityEngine.AssetBundleModule.md)

## Declaration

```csharp

```

### Description

Async unload operation for an [AssetBundle](AssetBundle.md).

### Public Methods

| Method | Description |
| --- | --- |
| [WaitForCompletion](AssetBundleUnloadOperation.WaitForCompletion.md) | Synchronously waits for the operation to complete. |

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
