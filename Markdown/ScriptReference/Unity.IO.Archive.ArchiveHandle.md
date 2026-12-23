---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.IO.Archive.ArchiveHandle.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.IO.Archive.ArchiveHandle.html"
source_sha256: 1f8208725f2c13ac6de811dd0a4f761302b56737d970b016bb4a41c16dfbf927
---

# ArchiveHandle

struct in
Unity.IO.Archive

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Represents an asynchronous operation handle that references an archive.

Additional resources: [ArchiveFileInterface.MountAsync](Unity.IO.Archive.ArchiveFileInterface.MountAsync.md)

### Properties

| Property | Description |
| --- | --- |
| [Compression](Unity.IO.Archive.ArchiveHandle.Compression.md) | The type of compression the archive uses. |
| [IsStreamed](Unity.IO.Archive.ArchiveHandle.IsStreamed.md) | Indicates if the archive contains streamed blocks. |
| [JobHandle](Unity.IO.Archive.ArchiveHandle.JobHandle.md) | JobHandle of the mount operation. |
| [Status](Unity.IO.Archive.ArchiveHandle.Status.md) | Status of the archive mount operation. |

### Public Methods

| Method | Description |
| --- | --- |
| [GetFileInfo](Unity.IO.Archive.ArchiveHandle.GetFileInfo.md) | Retrieves information about files included in the archive. |
| [GetMountPath](Unity.IO.Archive.ArchiveHandle.GetMountPath.md) | Retrieves the path where the archive was mounted. |
| [Unmount](Unity.IO.Archive.ArchiveHandle.Unmount.md) | Removes the archive from its mount point. |
