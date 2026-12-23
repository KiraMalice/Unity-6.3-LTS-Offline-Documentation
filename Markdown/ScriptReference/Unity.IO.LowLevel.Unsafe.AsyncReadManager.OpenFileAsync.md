---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.IO.LowLevel.Unsafe.AsyncReadManager.OpenFileAsync.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.IO.LowLevel.Unsafe.AsyncReadManager.OpenFileAsync.html"
source_sha256: c5949f0daacee7f0072994843f584efae279e09e001df90d8c113ece5a7600a1
---

# [AsyncReadManager](Unity.IO.LowLevel.Unsafe.AsyncReadManager.md).OpenFileAsync

## Declaration

```csharp
public static Unity.IO.LowLevel.Unsafe.FileHandle OpenFileAsync(string fileName);
```

### Parameters

| Parameter | Description |
| --- | --- |
| fileName | The path to the file to be opened. |

### Returns

**FileHandle**
The FileHandle of the file being opened. Use the FileHandle to check the status of the open operation, to read the file, and to close the file when done.

### Description

Opens the file asynchronously.

**Note:** WebGL builds do not support using `AsyncReadManager` to open files from a remote web server; for example, from the path `Application.streamingAssetsPath` which maps to a URL on a remote web server.

```csharp
using System.IO;
using Unity.IO.LowLevel.Unsafe;
using UnityEngine;

class AsyncOpenSample : MonoBehaviour
{
    FileHandle fileHandle;
    public unsafe void Start()
    {
        string filePath = Path.Combine(Application.streamingAssetsPath, "myfile.bin");

        fileHandle = AsyncReadManager.OpenFileAsync(filePath);
    }

    public unsafe void Update()
    {
        if (fileHandle.IsValid() && fileHandle.JobHandle.IsCompleted)
        {
            fileHandle.Close().Complete();
        }
    }
}
```
