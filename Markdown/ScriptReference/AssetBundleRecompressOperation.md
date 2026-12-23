---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetBundleRecompressOperation.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetBundleRecompressOperation.html"
source_sha256: 7973e92be48c1e547460de8a1948b7cc88fd668382840b9d57f15d2562316c41
---

# AssetBundleRecompressOperation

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

Asynchronous [AssetBundle](AssetBundle.md) recompression from one compression method and level to another.

Additional resources: [AssetBundle.RecompressAssetBundleAsync](AssetBundle.RecompressAssetBundleAsync.md), [AsyncOperation](AsyncOperation.md).

### Properties

| Property | Description |
| --- | --- |
| [humanReadableResult](AssetBundleRecompressOperation-humanReadableResult.md) | A string describing the recompression operation result (Read Only). |
| [inputPath](AssetBundleRecompressOperation-inputPath.md) | Path of the AssetBundle being recompressed (Read Only). |
| [outputPath](AssetBundleRecompressOperation-outputPath.md) | Path of the resulting recompressed AssetBundle (Read Only). |
| [result](AssetBundleRecompressOperation-result.md) | Result of the recompression operation. |
| [success](AssetBundleRecompressOperation-success.md) | True if the recompress operation is complete and was successful, otherwise false (Read Only). |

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
