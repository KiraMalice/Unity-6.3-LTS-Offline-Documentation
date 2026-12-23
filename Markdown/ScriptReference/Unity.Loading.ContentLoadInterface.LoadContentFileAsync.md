---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Loading.ContentLoadInterface.LoadContentFileAsync.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Loading.ContentLoadInterface.LoadContentFileAsync.html"
source_sha256: ee44528b56560c95e348c0b53f20d0b1191ab2b99c9956a3f05586b98ac5a1f6
---

# [ContentLoadInterface](Unity.Loading.ContentLoadInterface.md).LoadContentFileAsync

## Declaration

```csharp
public static Unity.Loading.ContentFile LoadContentFileAsync(Unity.Content.ContentNamespace nameSpace,
string filename,
NativeArray<ContentFile> dependencies,
Unity.Jobs.JobHandle dependentFence);
```

### Parameters

| Parameter | Description |
| --- | --- |
| nameSpace | The [ContentNamespace](Unity.Content.ContentNamespace.md) used to filter the results. |
| filename | Path of the file on disk. |
| dependencies | List of the [ContentFile](Unity.Loading.ContentFile.md)s that will be referenced by the file being loaded. The ordering must match the ordering returned from the build process. [ContentFile.GlobalTableDependency](Unity.Loading.ContentFile.GlobalTableDependency.md) can be used to indicate that the PersistentManager should be used to resolve references. This allows references to files such as "unity default resources". |
| dependentFence | The load will not begin until this [JobHandle](Unity.Jobs.JobHandle.md) completes. A default [JobHandle](Unity.Jobs.JobHandle.md) can be used if there is no dependency. |

### Returns

**ContentFile**
Handle to access the results of the load process.

### Description

Loads a serialized file asynchronously from disk.

The status of the load operation can be accessed using the returned [ContentFile](Unity.Loading.ContentFile.md). Objects loaded with this function will not be garbage collected; the user is responsible for calling [ContentFile.UnloadAsync](Unity.Loading.ContentFile.UnloadAsync.md) to free resources when they are no longer required. The user must call [ContentFile.UnloadAsync](Unity.Loading.ContentFile.UnloadAsync.md) even if the load fails.

```csharp
using System.Collections;
using Unity.Collections;
using Unity.Content;
using Unity.Loading;
using UnityEngine;

public class SampleBehaviour : MonoBehaviour
{
    public IEnumerator Start()
    {
        NativeArray<ContentFile> empty = new NativeArray<ContentFile>();
        ContentFile depFileHandle = ContentLoadInterface.LoadContentFileAsync(ContentNamespace.Default, "path/to/depfile", empty);

        NativeArray<ContentFile> depFiles = new NativeArray<ContentFile>(1, Allocator.Temp);
        depFiles[0] = depFileHandle;
        ContentFile rootFileHandle = ContentLoadInterface.LoadContentFileAsync(ContentNamespace.Default, "path/to/rootfile", depFiles);
        depFiles.Dispose();

        // yield coroutine until loading is complete
        while (rootFileHandle.LoadingStatus == LoadingStatus.InProgress)
            yield return null;

        ulong localFileIdentifierOfObjectIWant = 25;
        GameObject obj = (GameObject)rootFileHandle.GetObject(localFileIdentifierOfObjectIWant);

        // When done using obj. unload both files.
        ContentFileUnloadHandle unloadHandleRoot = rootFileHandle.UnloadAsync();
        ContentFileUnloadHandle unloadHandleDep = depFileHandle.UnloadAsync();

        // yield coroutine until loading is complete
        while (!unloadHandleRoot.IsCompleted || !unloadHandleRoot.IsCompleted)
            yield return null;

        // file is now completly unloaded. obj has been deleted
    }
}
```
