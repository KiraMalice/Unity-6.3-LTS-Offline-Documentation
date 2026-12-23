---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.IO.LowLevel.Unsafe.FileHandle.Status.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.IO.LowLevel.Unsafe.FileHandle.Status.html"
source_sha256: d41379ca89b7df0a2eba0908c1bd7be452eaab85e99e27f7ab1cd628248ef32f
---

# [FileHandle](Unity.IO.LowLevel.Unsafe.FileHandle.md).Status

## Declaration

```csharp
public Unity.IO.LowLevel.Unsafe.FileStatus Status;
```

### Description

The current status of this FileHandle.

After you call [AsyncReadManager.OpenFileAsync](Unity.IO.LowLevel.Unsafe.AsyncReadManager.OpenFileAsync.md), the FileHandle enters the [FileStatus.Pending](Unity.IO.LowLevel.Unsafe.FileStatus.Pending.md) state. Once the open operation completes, the status changes to either [FileStatus.Open](Unity.IO.LowLevel.Unsafe.FileStatus.Open.md) or [FileStatus.Closed](Unity.IO.LowLevel.Unsafe.FileStatus.Closed.md) (if the file failed to open).  
  
Note: When the close operation completes, the FileHandle is disposed and becomes invalid. You can use the JobHandle returned by [Close](Unity.IO.LowLevel.Unsafe.FileHandle.Close.md) to check for close operation completion.
