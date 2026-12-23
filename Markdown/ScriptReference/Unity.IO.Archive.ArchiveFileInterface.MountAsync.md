---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.IO.Archive.ArchiveFileInterface.MountAsync.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.IO.Archive.ArchiveFileInterface.MountAsync.html"
source_sha256: 2a703ef663c6ba274177584454124a7580483a973553f8a681b86b2c6f53e86f
---

# [ArchiveFileInterface](Unity.IO.Archive.ArchiveFileInterface.md).MountAsync

## Declaration

```csharp
public static Unity.IO.Archive.ArchiveHandle MountAsync(Unity.Content.ContentNamespace namespaceId,
string filePath,
string prefix);
```

### Parameters

| Parameter | Description |
| --- | --- |
| namespaceId | ContentNamespace identifier. |
| filePath | Path of the archive on disk. |
| prefix | Mount point identifier. Set to an empty string if no prefix should be used. |

### Returns

**ArchiveHandle**
Returns an operation handle that references the archive.

### Description

Loads all files in an archive to a mount point.

The mounted files can only be accessed through APIs that use Unity's virtual file system such as [AsyncReadManager](Unity.IO.LowLevel.Unsafe.AsyncReadManager.md). They cannot be accessed through the regular C# APIs such as System.IO.
