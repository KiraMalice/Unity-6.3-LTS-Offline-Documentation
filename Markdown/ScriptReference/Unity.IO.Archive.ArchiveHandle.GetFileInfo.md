---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.IO.Archive.ArchiveHandle.GetFileInfo.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.IO.Archive.ArchiveHandle.GetFileInfo.html"
source_sha256: 0a4422b8df115123c11f848e2251d4323fca165fce2a65fe91c8476d6216ce13
---

# [ArchiveHandle](Unity.IO.Archive.ArchiveHandle.md).GetFileInfo

## Declaration

```csharp
public ArchiveFileInfo[] GetFileInfo();
```

### Returns

**ArchiveFileInfo[]**
Returns array of [ArchiveFileInfo](Unity.IO.Archive.ArchiveFileInfo.md) structs, describing each file included in the archive.

### Description

Retrieves information about files included in the archive.

Only accessible if the archive loaded successfully.
