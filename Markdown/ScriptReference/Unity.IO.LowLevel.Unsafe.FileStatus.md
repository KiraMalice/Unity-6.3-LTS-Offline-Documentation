---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.IO.LowLevel.Unsafe.FileStatus.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.IO.LowLevel.Unsafe.FileStatus.html"
source_sha256: 435007f81f58ab57dd6caea1255d844d13f8b285450f1a595d0ef8e9cc30f2a9
---

# FileStatus

enumeration

## Declaration

```csharp

```

### Description

The possible statuses of a [FileHandle](Unity.IO.LowLevel.Unsafe.FileHandle.md).

Additional resources: [FileHandle.Status](Unity.IO.LowLevel.Unsafe.FileHandle.Status.md), [AsyncReadManager.OpenFileAsync](Unity.IO.LowLevel.Unsafe.AsyncReadManager.OpenFileAsync.md)

### Properties

| Property | Description |
| --- | --- |
| [Closed](Unity.IO.LowLevel.Unsafe.FileStatus.Closed.md) | The file has been closed. |
| [Pending](Unity.IO.LowLevel.Unsafe.FileStatus.Pending.md) | The asynchronous operation to open the file is still in progress. |
| [Open](Unity.IO.LowLevel.Unsafe.FileStatus.Open.md) | The file is open for reading. |
| [OpenFailed](Unity.IO.LowLevel.Unsafe.FileStatus.OpenFailed.md) | The request to open this file has failed. You must still dispose of the FileHandle using FileHandle.Close. |
