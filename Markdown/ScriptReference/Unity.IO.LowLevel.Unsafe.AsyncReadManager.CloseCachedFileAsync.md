---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.IO.LowLevel.Unsafe.AsyncReadManager.CloseCachedFileAsync.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.IO.LowLevel.Unsafe.AsyncReadManager.CloseCachedFileAsync.html"
source_sha256: e7ac468360aab8efc5951f51604c9080c0993d612a09ead6a551de7fa1346b69
---

# [AsyncReadManager](Unity.IO.LowLevel.Unsafe.AsyncReadManager.md).CloseCachedFileAsync

## Declaration

```csharp
public static Unity.Jobs.JobHandle CloseCachedFileAsync(string fileName,
Unity.Jobs.JobHandle dependency);
```

### Parameters

| Parameter | Description |
| --- | --- |
| fileName | The path to the file to close. |
| dependency | (Optional) A JobHandle to wait on before performing the close. |

### Returns

**JobHandle**
A JobHandle that completes when the asynchronous close operation finishes.

### Description

Closes a file held open internally by the AsyncReadManager.

The AsyncReadManager has an internal cache of up to 10 open files, so use this method if you experience a sharing violation when trying to access one of these files that is held open.  
  
Note: Do not use this method for files opened with [OpenFileAsync](Unity.IO.LowLevel.Unsafe.AsyncReadManager.OpenFileAsync.md), as these files do not go into the AsyncReadManager's file cache. Use [FileHandle.Close](Unity.IO.LowLevel.Unsafe.FileHandle.Close.md) instead.
