---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.IO.LowLevel.Unsafe.FileHandle.JobHandle.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.IO.LowLevel.Unsafe.FileHandle.JobHandle.html"
source_sha256: 9f238146a97d658a29fe4f5b62a00d7b9869291a368a62ef7859884675cfe08e
---

# [FileHandle](Unity.IO.LowLevel.Unsafe.FileHandle.md).JobHandle

## Declaration

```csharp
public Unity.Jobs.JobHandle JobHandle;
```

### Description

The JobHandle of the asynchronous file open operation begun by the call to [AsyncReadManager.OpenFileAsync](Unity.IO.LowLevel.Unsafe.AsyncReadManager.OpenFileAsync.md) that returned this FileHandle instance.

This JobHandle completes when the file is open and ready to be read.
