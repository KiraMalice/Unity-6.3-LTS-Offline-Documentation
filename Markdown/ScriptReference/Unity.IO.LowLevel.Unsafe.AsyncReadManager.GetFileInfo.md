---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.IO.LowLevel.Unsafe.AsyncReadManager.GetFileInfo.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.IO.LowLevel.Unsafe.AsyncReadManager.GetFileInfo.html"
source_sha256: 6002a482f136918883baa534c8bafa13f48dcb2c3b762d2ddb281d5ad0c9a09d
---

# [AsyncReadManager](Unity.IO.LowLevel.Unsafe.AsyncReadManager.md).GetFileInfo

## Declaration

```csharp
public static Unity.IO.LowLevel.Unsafe.ReadHandle GetFileInfo(string filename,
FileInfoResult* result);
```

### Parameters

| Parameter | Description |
| --- | --- |
| filename | The name of the file to query. |
| result | A struct that this function fills in with information about the file upon completion of this asynchronous request. |

### Returns

**ReadHandle**
A read handle that you can use to monitor the progress and status of this GetFileInfo command.

### Description

Gets information about a file.

This function gets information about the specified file asynchronously without opening the file.
On completion of the asynchronous operation, the `result` parameter's [FileInfoResult.FileState](Unity.IO.LowLevel.Unsafe.FileInfoResult.FileState.md) member reports whether the file exists ([FileState.Exists](Unity.IO.LowLevel.Unsafe.FileState.Exists.md)) or not ([FileState.Absent](Unity.IO.LowLevel.Unsafe.FileState.Absent.md)).
If the file exists, the `result` parameter's [FileInfoResult.FileSize](Unity.IO.LowLevel.Unsafe.FileInfoResult.FileSize.md) member reports the size of the file in bytes. If the file is absent, the size is reported as zero.
