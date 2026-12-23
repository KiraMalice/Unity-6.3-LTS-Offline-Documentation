---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetDatabaseLoadOperation.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetDatabaseLoadOperation.html"
source_sha256: 2d3878e6d58643b60b61a19dce3ebeef4a138b15ad1c08b2e55b6b9735147381
---

# AssetDatabaseLoadOperation

class in
UnityEditor

/

Inherits from:[AsyncOperation](AsyncOperation.md)

## Declaration

```csharp

```

### Description

This operation allows you to track the progress and access the result of an asynchronus AssetDatabase load operation.

### Properties

| Property | Description |
| --- | --- |
| [LoadedObject](AssetDatabaseLoadOperation.LoadedObject.md) | The resulting Object of the asynchronus load operation. This will be null on failure. |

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
