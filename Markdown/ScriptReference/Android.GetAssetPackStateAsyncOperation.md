---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Android.GetAssetPackStateAsyncOperation.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Android.GetAssetPackStateAsyncOperation.html"
source_sha256: b2757d1f77c07c6f52292df652bf827af010f4130c1da06b203f9f3bf92d81c7
---

# GetAssetPackStateAsyncOperation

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

Represents an asynchronous Android asset pack state request operation. [AndroidAssetPacks.GetAssetPackStateAsync](Android.AndroidAssetPacks.GetAssetPackStateAsync.md) returns an instance of this class.

You can yield until the operation completes, or manually check whether it's done using isDone or keepWaiting properties.
Additional resources: [AndroidAssetPacks.GetAssetPackStateAsync](Android.AndroidAssetPacks.GetAssetPackStateAsync.md).

### Properties

| Property | Description |
| --- | --- |
| [isDone](Android.GetAssetPackStateAsyncOperation-isDone.md) | Checks if the operation is finished. |
| [keepWaiting](Android.GetAssetPackStateAsyncOperation-keepWaiting.md) | Checks if the operation is still running. |
| [size](Android.GetAssetPackStateAsyncOperation-size.md) | Gets the total size in bytes of all Android asset packs that had their status checked by this operation. |
| [states](Android.GetAssetPackStateAsyncOperation-states.md) | Gets the states of all Android asset packs that had their status checked by this operation. |

### Inherited Members

### Properties

| Property | Description |
| --- | --- |
| [keepWaiting](CustomYieldInstruction-keepWaiting.md) | Indicates if coroutine should be kept suspended. |
