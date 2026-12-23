---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.IO.LowLevel.Unsafe.VirtualFileSystem.GetLocalFileSystemName.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.IO.LowLevel.Unsafe.VirtualFileSystem.GetLocalFileSystemName.html"
source_sha256: e9344a97413cb2adb9af0e8ab67341e819ba36e896893fa794affe64c5acdbde
---

# [VirtualFileSystem](Unity.IO.LowLevel.Unsafe.VirtualFileSystem.md).GetLocalFileSystemName

## Declaration

```csharp
public static bool GetLocalFileSystemName(string vfsFileName,
out string localFileName,
out ulong localFileOffset,
out ulong localFileSize);
```

### Parameters

| Parameter | Description |
| --- | --- |
| vfsFileName | Virtual file entry to find. |
| localFileName | Out parameter containing the file on the local filesystem. |
| localFileOffset | Out parameter containing the offset inside of file on the local filesystem. |
| localFileSize | Out parameter containing the size inside of file on the local filesystem. |

### Returns

**bool**
Details were successfully found.

### Description

This method looks up the virtual file entry specified, and returns the details of that file within the file on the local filesystem.

It populates the localFileName, localFileOffset, and localFileSize parameters with the path of the file on the local filesystem that contains the virtual file, and the offset and size of the virtual file within it. This method returns true if the details were successfully found. It returns false if it was not possible. This can happen if the virtual file is contained in a memory filesystem, or in a compressed file.
