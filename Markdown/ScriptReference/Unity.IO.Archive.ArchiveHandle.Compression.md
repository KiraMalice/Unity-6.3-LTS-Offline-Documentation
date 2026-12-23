---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.IO.Archive.ArchiveHandle.Compression.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.IO.Archive.ArchiveHandle.Compression.html"
source_sha256: ac27105bd00e832cb113991eafae859794487ff75f19544ea0a1e8bdb24dbd22
---

# [ArchiveHandle](Unity.IO.Archive.ArchiveHandle.md).Compression

## Declaration

```csharp
public CompressionType Compression;
```

### Description

The type of compression the archive uses.

Only accessible if the archive loaded successfully.  
  
 Additional resources: [AssetBundles compression](../Manual/AssetBundles-Cache.md).

```csharp
using Unity.Content;
using Unity.IO.Archive;
using UnityEditor;
using UnityEngine;

public static class ArchiveUtilities
{
#if UNITY_EDITOR
    [MenuItem("Debug/Check Archive Compression")]
    static public void CheckCompression()
    {
        string archivePath = EditorUtility.OpenFilePanel("Pick AssetBundle or other Unity Archive file", "", "");
        if (archivePath.Length == 0)
            return;

        Debug.Log($"Bundle {archivePath} has compression type {GetArchiveCompression(archivePath)}");
    }
#endif

    static public UnityEngine.CompressionType GetArchiveCompression(string archivePath)
    {
        var archiveHandle = ArchiveFileInterface.MountAsync(ContentNamespace.Default, archivePath, "temp:");
        archiveHandle.JobHandle.Complete();

        if (archiveHandle.Status == ArchiveStatus.Failed)
            throw new System.ArgumentException($"Failed to load {archivePath}");

        var compression = archiveHandle.Compression;
        archiveHandle.Unmount().Complete();

        return compression;
    }
}
```
