---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Android.DownloadAssetPackAsyncOperation.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Android.DownloadAssetPackAsyncOperation.html"
source_sha256: 078700072ec2cb7ac69ff93828a2d8240ac675acb6065f00dce3f96ee1d3be33
---

# DownloadAssetPackAsyncOperation

class in
UnityEngine.Android

/

Inherits from:[CustomYieldInstruction](CustomYieldInstruction.md)

/

Implemented in:[UnityEngine.AndroidJNIModule](UnityEngine.AndroidJNIModule.md)

## Declaration

```csharp

```

### Description

Represents an asynchronous Android asset pack download operation. [AndroidAssetPacks.DownloadAssetPackAsync](Android.AndroidAssetPacks.DownloadAssetPackAsync.md) returns an instance of this class.

You can yield until the operation completes, or manually check whether it's done using isDone or keepWaiting properties. You can also track the progress of the operation using the progress property.
Additional resources: [AndroidAssetPacks.DownloadAssetPackAsync](Android.AndroidAssetPacks.DownloadAssetPackAsync.md).

### Properties

| Property | Description |
| --- | --- |
| [downloadedAssetPacks](Android.DownloadAssetPackAsyncOperation-downloadedAssetPacks.md) | Gets the names of Android asset packs downloaded by this operation. |
| [downloadFailedAssetPacks](Android.DownloadAssetPackAsyncOperation-downloadFailedAssetPacks.md) | Gets the names of Android asset packs that failed to download. |
| [isDone](Android.DownloadAssetPackAsyncOperation-isDone.md) | Checks if the operation is finished. |
| [keepWaiting](Android.DownloadAssetPackAsyncOperation-keepWaiting.md) | Checks if the operation is still running. |
| [progress](Android.DownloadAssetPackAsyncOperation-progress.md) | Gets the progress of the operation. |

### Inherited Members

### Properties

| Property | Description |
| --- | --- |
| [keepWaiting](CustomYieldInstruction-keepWaiting.md) | Indicates if coroutine should be kept suspended. |
