---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetBundleCreateRequest.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetBundleCreateRequest.html"
source_sha256: aa962aad3dc29856978b0088b9e111bb3ff392eccb463503f60dfc8defe6d3a5
---

# AssetBundleCreateRequest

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

Asynchronous load request for an [AssetBundle](AssetBundle.md).

Additional resources: [AssetBundle.LoadFromFileAsync](AssetBundle.LoadFromFileAsync.md), [AssetBundle.LoadFromMemoryAsync](AssetBundle.LoadFromMemoryAsync.md), [AssetBundle.LoadFromStreamAsync](AssetBundle.LoadFromStreamAsync.md), [AsyncOperation](AsyncOperation.md).

### Properties

| Property | Description |
| --- | --- |
| [assetBundle](AssetBundleCreateRequest-assetBundle.md) | Asset object being loaded (Read Only). |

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
