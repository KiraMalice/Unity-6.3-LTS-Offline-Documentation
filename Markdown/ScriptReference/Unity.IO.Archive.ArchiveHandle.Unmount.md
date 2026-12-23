---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.IO.Archive.ArchiveHandle.Unmount.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.IO.Archive.ArchiveHandle.Unmount.html"
source_sha256: fd3970927c0daa398f629729b0450137f0af29e1d3241f8f3a405f80184a2ac6
---

# [ArchiveHandle](Unity.IO.Archive.ArchiveHandle.md).Unmount

## Declaration

```csharp
public Unity.Jobs.JobHandle Unmount();
```

### Returns

**JobHandle**
Returns the JobHandle of the unmount operation.

### Description

Removes the archive from its mount point.

You must call this function for archives that mounted successfully or failed, otherwise you will have a memory leak.
