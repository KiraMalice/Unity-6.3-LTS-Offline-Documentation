---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Android.RequestToUseMobileDataAsyncOperation.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Android.RequestToUseMobileDataAsyncOperation.html"
source_sha256: c59ddbd8cd97d3740b727918434434c53533fced143a283e2a88acf43e418a40
---

# RequestToUseMobileDataAsyncOperation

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

Represents an asynchronous operation that requests to use mobile data to download Android asset packs.

[AndroidAssetPacks.RequestToUseMobileDataAsync](Android.AndroidAssetPacks.RequestToUseMobileDataAsync.md) returns an instance of this class.
You can yield until the operation completes, or manually check whether it's done using isDone or keepWaiting properties.
Additional resources: [AndroidAssetPacks.RequestToUseMobileDataAsync](Android.AndroidAssetPacks.RequestToUseMobileDataAsync.md).

### Properties

| Property | Description |
| --- | --- |
| [isDone](Android.RequestToUseMobileDataAsyncOperation-isDone.md) | Checks if the operation is finished. |
| [keepWaiting](Android.RequestToUseMobileDataAsyncOperation-keepWaiting.md) | Checks if the operation is still running. |
| [result](Android.RequestToUseMobileDataAsyncOperation-result.md) | Indicates whether the end user allowed the application to use mobile data to download Android asset packs. |

### Inherited Members

### Properties

| Property | Description |
| --- | --- |
| [keepWaiting](CustomYieldInstruction-keepWaiting.md) | Indicates if coroutine should be kept suspended. |
