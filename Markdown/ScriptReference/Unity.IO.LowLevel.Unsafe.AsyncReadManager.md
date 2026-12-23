---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.IO.LowLevel.Unsafe.AsyncReadManager.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.IO.LowLevel.Unsafe.AsyncReadManager.html"
source_sha256: aac4c7ebdc51ceea26fa2ffefbd600378f07ca04a49663812795dcbd5d51d8e4
---

# AsyncReadManager

class in
Unity.IO.LowLevel.Unsafe

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

With the AsyncReadManager, you can perform asynchronous I/O operations through Unity's virtual file system. You can perform these operations on any thread or job.

### Static Methods

| Method | Description |
| --- | --- |
| [CloseCachedFileAsync](Unity.IO.LowLevel.Unsafe.AsyncReadManager.CloseCachedFileAsync.md) | Closes a file held open internally by the AsyncReadManager. |
| [GetFileInfo](Unity.IO.LowLevel.Unsafe.AsyncReadManager.GetFileInfo.md) | Gets information about a file. |
| [OpenFileAsync](Unity.IO.LowLevel.Unsafe.AsyncReadManager.OpenFileAsync.md) | Opens the file asynchronously. |
| [Read](Unity.IO.LowLevel.Unsafe.AsyncReadManager.Read.md) | Issues an asynchronous file read operation. Returns a ReadHandle. |
| [ReadDeferred](Unity.IO.LowLevel.Unsafe.AsyncReadManager.ReadDeferred.md) | Queues a set of read operations for a file once the specified Jobs have completed. |
