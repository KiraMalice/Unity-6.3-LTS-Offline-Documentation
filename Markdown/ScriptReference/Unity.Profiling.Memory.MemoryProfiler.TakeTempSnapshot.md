---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Profiling.Memory.MemoryProfiler.TakeTempSnapshot.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Profiling.Memory.MemoryProfiler.TakeTempSnapshot.html"
source_sha256: 2c77fa16ba86c9a0397d5b7fdfaaee9be061647aa523bf611b0ec1ccc6b850b9
---

# [MemoryProfiler](Unity.Profiling.Memory.MemoryProfiler.md).TakeTempSnapshot

## Declaration

```csharp
public static void TakeTempSnapshot(Action<string,bool> finishCallback,
Unity.Profiling.Memory.CaptureFlags captureFlags);
```

### Parameters

| Parameter | Description |
| --- | --- |
| finishCallback | Event that is fired once the memory snapshot has finished the process of capturing data. |
| captureFlags | Flag mask defining the content of the memory snapshot. |

### Description

Triggers a memory snapshot capture to the [Application.temporaryCachePath](Application-temporaryCachePath.md) folder.

Internally [MemoryProfiler.TakeSnapshot](Unity.Profiling.Memory.MemoryProfiler.TakeSnapshot.md) is called with the destination path set to the "<[Application.temporaryCachePath](Application-temporaryCachePath.md)>/<projectName>.snap".

```csharp
using System.Collections;
using System.IO;
using Unity.Profiling.Memory;
using UnityEngine;

public static class MemoryProfilerExample
{
    public static IEnumerator TakeSnapshot()
    {
        bool snapshotFinished = false;
        string resultingSnapshotPath = null;
        MemoryProfiler.TakeTempSnapshot((filePath, success) =>
        {
            snapshotFinished = true;
            if (success)
            {
                resultingSnapshotPath = Path.GetFullPath(filePath);
                Debug.Log($"Snapshot captured and stored at {resultingSnapshotPath}.");
            }
            else
            {
                Debug.LogError("Failed to take a snapshot.");
            }
        },
            CaptureFlags.ManagedObjects | CaptureFlags.NativeObjects | CaptureFlags.NativeAllocations);

        while (!snapshotFinished)
        {
            yield return null;
        }

        if (resultingSnapshotPath != null && File.Exists(resultingSnapshotPath))
        {
            var fileName = Path.GetFileName(resultingSnapshotPath);
            // Ensure a unique file name to move this file to.
            var finalPath = Path.Combine(Application.persistentDataPath, "DateTime.Now.Ticks" + fileName);

            // Remove any pre-existing file first.
            if (File.Exists(finalPath))
                File.Delete(finalPath);

            //  Move the file out of the temporary cache to somewhere more permanent.
            File.Move(resultingSnapshotPath, finalPath);

            // If you don't have access to the Player's file system you could also upload the file to an end-point that is accessible to you here.
        }
    }
}
```

Additional resources: [Application.temporaryCachePath](Application-temporaryCachePath.md), [MemoryProfiler.TakeSnapshot](Unity.Profiling.Memory.MemoryProfiler.TakeSnapshot.md).
