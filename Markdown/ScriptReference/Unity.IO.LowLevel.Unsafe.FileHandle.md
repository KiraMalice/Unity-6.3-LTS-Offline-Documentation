---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.IO.LowLevel.Unsafe.FileHandle.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.IO.LowLevel.Unsafe.FileHandle.html"
source_sha256: a68bf55018ac02af32612626964396e339f9ec6138e58e49eb7f3c528ccd05e8
---

# FileHandle

struct in
Unity.IO.LowLevel.Unsafe

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

A handle to an asynchronously opened file.

Opening a file with [AsyncReadManager.OpenFileAsync](Unity.IO.LowLevel.Unsafe.AsyncReadManager.OpenFileAsync.md) returns a FileHandle instance. You can use this handle to check the status of the asynchronous open operation.  
  
Use [AsyncReadManager.Read](Unity.IO.LowLevel.Unsafe.AsyncReadManager.Read.md) to read the data in the file after the open operation is complete. This will automatically wait for the open operation to complete, and give the ReadHandle a WaitingOnJob ReadStatus while it does so. If using [AsyncReadManager.ReadDeferred](Unity.IO.LowLevel.Unsafe.AsyncReadManager.ReadDeferred.md) instead, you should make sure that the passed in JobHandle waits on this [JobHandle](Unity.IO.LowLevel.Unsafe.FileHandle.JobHandle.md) to schedule the read job after the open operation finishes.  
  
Always call [Close](Unity.IO.LowLevel.Unsafe.FileHandle.Close.md) on the FileHandle when finished to avoid memory leaks and holding a file open. You must call close even if the open operation failed, to dispose of the FileHandle.  
  
To write to a file, use the standard .NET File APIs, such as System.IO.StreamWriter. You must close this FileHandle before you can read or write to the file with other APIs. (If a file is held open by the [AsyncReadManager](Unity.IO.LowLevel.Unsafe.AsyncReadManager.md)'s file cache, you can use [AsyncReadManager.CloseCachedFileAsync](Unity.IO.LowLevel.Unsafe.AsyncReadManager.CloseCachedFileAsync.md) to close it, but do not use that API to close files for which you have a FileHandle as these are not in the cache.)

### Properties

| Property | Description |
| --- | --- |
| [JobHandle](Unity.IO.LowLevel.Unsafe.FileHandle.JobHandle.md) | The JobHandle of the asynchronous file open operation begun by the call to AsyncReadManager.OpenFileAsync that returned this FileHandle instance. |
| [Status](Unity.IO.LowLevel.Unsafe.FileHandle.Status.md) | The current status of this FileHandle. |

### Public Methods

| Method | Description |
| --- | --- |
| [Close](Unity.IO.LowLevel.Unsafe.FileHandle.Close.md) | Asynchronously closes the file referenced by this FileHandle and disposes the FileHandle instance. |
| [IsValid](Unity.IO.LowLevel.Unsafe.FileHandle.IsValid.md) | Reports whether this FileHandle instance is valid. |
