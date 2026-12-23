---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.IO.LowLevel.Unsafe.ReadHandle.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.IO.LowLevel.Unsafe.ReadHandle.html"
source_sha256: 24014547c6148181c1e8595570187d4206153bd17b4c91570fef81ba95e79d58
---

# ReadHandle

struct in
Unity.IO.LowLevel.Unsafe

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

You can use this handle to query the status of an asynchronous read operation. Note: To avoid a memory leak, you must call Dispose.

### Properties

| Property | Description |
| --- | --- |
| [JobHandle](Unity.IO.LowLevel.Unsafe.ReadHandle.JobHandle.md) | JobHandle that completes when the read operation completes. |
| [ReadCount](Unity.IO.LowLevel.Unsafe.ReadHandle.ReadCount.md) | The number of read commands performed for this read operation. Will return zero until the reads have begun. |
| [Status](Unity.IO.LowLevel.Unsafe.ReadHandle.Status.md) | Current state of the read operation. |

### Public Methods

| Method | Description |
| --- | --- |
| [Cancel](Unity.IO.LowLevel.Unsafe.ReadHandle.Cancel.md) | Cancels the AsyncReadManager.Read operation on this handle. |
| [Dispose](Unity.IO.LowLevel.Unsafe.ReadHandle.Dispose.md) | Disposes the ReadHandle. Use this to free up internal resources for reuse. |
| [GetBytesRead](Unity.IO.LowLevel.Unsafe.ReadHandle.GetBytesRead.md) | Returns the total number of bytes read by all the ReadCommand operations the asynchronous file read request. |
| [GetBytesReadArray](Unity.IO.LowLevel.Unsafe.ReadHandle.GetBytesReadArray.md) | Returns an array containing the number of bytes read by the ReadCommand operations during the asynchronous file read request, where each index corresponds to the ReadCommand index. |
| [IsValid](Unity.IO.LowLevel.Unsafe.ReadHandle.IsValid.md) | Check if the ReadHandle is valid. |
