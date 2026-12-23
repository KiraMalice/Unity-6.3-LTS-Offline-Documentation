---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.IO.LowLevel.Unsafe.AsyncReadManager.ReadDeferred.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.IO.LowLevel.Unsafe.AsyncReadManager.ReadDeferred.html"
source_sha256: 1708a004f57f1df316093b8e488487061d932859c7dbff6e8420ec7678a03726
---

# [AsyncReadManager](Unity.IO.LowLevel.Unsafe.AsyncReadManager.md).ReadDeferred

## Declaration

```csharp
public static Unity.IO.LowLevel.Unsafe.ReadHandle ReadDeferred(ref Unity.IO.LowLevel.Unsafe.FileHandle fileHandle,
ReadCommandArray* readCmdArray,
Unity.Jobs.JobHandle dependency);
```

### Parameters

| Parameter | Description |
| --- | --- |
| fileHandle | The FileHandle to be read from, opened by [AsyncReadManager.OpenFileAsync](Unity.IO.LowLevel.Unsafe.AsyncReadManager.OpenFileAsync.md). |
| readCmdArray | A pointer to a struct containing the read commands to queue. |
| dependency | The dependency that will trigger the read to begin. |

### Returns

**ReadHandle**
A [ReadHandle](Unity.IO.LowLevel.Unsafe.ReadHandle.md) object you can to use to check the status and monitor the progress of the read operations.

### Description

Queues a set of read operations for a file once the specified Jobs have completed.

This function does not make a copy of the [ReadCommandArray](Unity.IO.LowLevel.Unsafe.ReadCommandArray.md) struct passed as a parameter. You can change the read commands until the Jobs passed to this function as a dependency are complete. The read will automatically wait for the [FileHandle.JobHandle](Unity.IO.LowLevel.Unsafe.FileHandle.JobHandle.md) to be complete.  
  
As an unsafe, low-level API, it is the user's responsibility to avoid changing or freeing the [ReadCommandArray](Unity.IO.LowLevel.Unsafe.ReadCommandArray.md) after the read operation has started. Doing so could lead to buffer overruns and race conditions. (If you change the number of commands, remember to update the [ReadCommandArray.CommandCount](Unity.IO.LowLevel.Unsafe.ReadCommandArray.CommandCount.md) field, too.)  
  
**Note:** WebGL builds do not support using `AsyncReadManager` to open files from a remote web server; for example, from the path `Application.streamingAssetsPath` which maps to a URL on a remote web server.

```csharp
using System.IO;
using Unity.Collections;
using Unity.IO.LowLevel.Unsafe;
using Unity.Collections.LowLevel.Unsafe;
using UnityEngine;
using Unity.Jobs;

class AsyncReadSample : MonoBehaviour
{
    static string TestFilename = Path.Combine(Application.streamingAssetsPath, "myfile.bin");

    public unsafe struct ReadCommandJob : IJob
    {
        public NativeArray<ReadCommandArray> ReadCmdArrayNative;

        public void Execute()
        {
            const int kReadCount = 1;
            const int kReadSize = 2048;

            ReadCommand* readCmds = (ReadCommand*)UnsafeUtility.Malloc(sizeof(ReadCommand) * kReadCount, 16, Allocator.Persistent);

            readCmds[0] = new ReadCommand()
            {
                Buffer = (byte*)UnsafeUtility.Malloc(kReadSize, 16, Allocator.Persistent),
                Offset = 0,
                Size = kReadSize
            };

            ReadCmdArrayNative[0] = new ReadCommandArray
            {
                ReadCommands = readCmds,
                CommandCount = kReadCount
            };
        }
    }

    public unsafe void SetupReadInJob()
    {
        NativeArray<ReadCommandArray> readCmdArrayNative = new NativeArray<ReadCommandArray>(1, Allocator.Persistent);
        ReadCommandArray* readCmdArrayPtr = (ReadCommandArray*)readCmdArrayNative.GetUnsafePtr();

        FileHandle fileHandle = AsyncReadManager.OpenFileAsync(TestFilename);

        var createReadCommandJob = new ReadCommandJob
        {
            ReadCmdArrayNative = readCmdArrayNative
        }.Schedule();

        ReadHandle readHandle = AsyncReadManager.ReadDeferred(fileHandle, readCmdArrayPtr, createReadCommandJob);

        JobHandle closeJob = fileHandle.Close(readHandle.JobHandle);

        createReadCommandJob.Complete(); // Ensure the NativeArray is finished with before using
        closeJob.Complete();

        // ... Use the data read into the buffer

        readHandle.Dispose();

        for (int i = 0; i < readCmdArrayNative[0].CommandCount; i++)
            UnsafeUtility.Free(readCmdArrayNative[0].ReadCommands[i].Buffer, Allocator.Persistent);
        UnsafeUtility.Free(readCmdArrayNative[0].ReadCommands, Allocator.Persistent);

        readCmdArrayNative.Dispose();
    }
}
```
