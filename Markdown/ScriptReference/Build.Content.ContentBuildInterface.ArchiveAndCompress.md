---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Build.Content.ContentBuildInterface.ArchiveAndCompress.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Build.Content.ContentBuildInterface.ArchiveAndCompress.html"
source_sha256: 6e4f810b9ce3d1ccca913b248b1e94cb7864f3e94f67bbab7766d40e1a2d7715
---

# [ContentBuildInterface](Build.Content.ContentBuildInterface.md).ArchiveAndCompress

## Declaration

```csharp
public static uint ArchiveAndCompress(ResourceFile[] resourceFiles,
string outputBundlePath,
BuildCompression compression);
```

## Declaration

```csharp
public static uint ArchiveAndCompress(ResourceFile[] resourceFiles,
string outputBundlePath,
BuildCompression compression,
bool stripUnityVersion);
```

### Parameters

| Parameter | Description |
| --- | --- |
| resourceFiles | Array of [ResourceFile](Build.Content.ResourceFile.md) structs pointing to the files that should be copied into the Archive. |
| outputBundlePath | File path of the output Archive file. |
| compression | Type of compression to apply to the content of the Archive. |
| stripUnityVersion | By default the Archive file will record the version of the Unity Editor that created the Archive. When true is passed for this parameter the version will not be recorded in the Archive header. This can be useful when rebuilding AssetBundles after a minor upgrade of the Unity Editor, to make sure otherwise identical AssetBundles generate the exact same full-file content. Note: The CRC and hash values calculated by Unity for AssetBundles ignore the Archive Header. So it is not necessary to strip the Unity Version in the Archive Header when using those for integrity and version tracking. |

### Description

Create a Unity archive file, containing the content of one or more resource files.

Generate a Unity Archive file. This low level API is exposed primarily for use by the **Scriptable Build Pipeline** package.
For example, when building AssetBundles using [BuildPipeline.BuildAssetBundles](BuildPipeline.BuildAssetBundles.md) it is not necessary to call this API because the AssetBundle Archive files are created automatically.  
  
 Additional resources: [ArchiveFileInterface](Unity.IO.Archive.ArchiveFileInterface.md).
