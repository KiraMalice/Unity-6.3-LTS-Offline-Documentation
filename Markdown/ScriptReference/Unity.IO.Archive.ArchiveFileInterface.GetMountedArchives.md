---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.IO.Archive.ArchiveFileInterface.GetMountedArchives.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.IO.Archive.ArchiveFileInterface.GetMountedArchives.html"
source_sha256: c184abcf41e9847981e198b431d1b536421338e26ff41963ffd78d4d4b6bf4b0
---

# [ArchiveFileInterface](Unity.IO.Archive.ArchiveFileInterface.md).GetMountedArchives

## Declaration

```csharp
public static ArchiveHandle[] GetMountedArchives(Unity.Content.ContentNamespace namespaceId);
```

### Parameters

| Parameter | Description |
| --- | --- |
| namespaceId | ContentNamespace identifier. |

### Returns

**ArchiveHandle[]**
Returns operation handles that reference mounted archives.

### Description

Retrieves all mounted archives.
