---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/BuildAssetBundleOptions.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/BuildAssetBundleOptions.html"
source_sha256: 6c663855358f549fda776a38c24c25f155c13fc8f5c9706e230df9887ea069f1
---

# BuildAssetBundleOptions

enumeration

## Declaration

```csharp

```

### Description

Asset Bundle building options.

These flags allow you to configure options when calling [BuildPipeline.BuildAssetBundles](BuildPipeline.BuildAssetBundles.md).  
  
 Use AssetBundleOptions to control the compression level of the AssetBundles.
By default, AssetBundles are built with full file compression using [CompressionType.Lzma](CompressionType.Lzma.md).
To compress the AssetBundle data into individual segments, use [BuildAssetBundleOptions.ChunkBasedCompression](BuildAssetBundleOptions.ChunkBasedCompression.md).
To avoid compressing the data, use [BuildAssetBundleOptions.UncompressedAssetBundle](BuildAssetBundleOptions.UncompressedAssetBundle.md).  
  
 Additional resources: [AssetBundle](AssetBundle.md), [BuildPipeline.BuildAssetBundles](BuildPipeline.BuildAssetBundles.md)

```csharp
//Create a folder (right click in the Assets folder and go to Create>Folder), and name it “Editor” if it doesn’t already exist
//Place this script in the Editor folder

//This script creates a new Menu named “Build Asset” and new options within the menu named “Normal” and “Strict Mode”. Click these menu items to build an AssetBundle into a folder with either no extra build options, or a strict build.

using UnityEngine;
using UnityEditor;

public class Example
{
    //Creates a new menu (Build Asset Bundles) and item (Normal) in the Editor
    [MenuItem("Build Asset Bundles/Normal")]
    static void BuildABsNone()
    {
        //Build AssetBundles with no special options
        //They will be written in the custom folder ("MyAssetBuilds") which needs to exist prior to this call.
        BuildPipeline.BuildAssetBundles("Assets/MyAssetBuilds", BuildAssetBundleOptions.None, BuildTarget.StandaloneOSX);
    }

    //Creates a new item (Strict Mode) in the new Build Asset Bundles menu
    [MenuItem("Build Asset Bundles/Strict Mode")]
    static void BuildABsStrict()
    {
        //Build the AssetBundles in strict mode (build fails if any errors are detected)
        BuildPipeline.BuildAssetBundles("Assets/MyAssetBuilds", BuildAssetBundleOptions.StrictMode, BuildTarget.StandaloneOSX);
    }
}
```

### Properties

| Property | Description |
| --- | --- |
| [None](BuildAssetBundleOptions.None.md) | Build assetBundle without any special option. |
| [UncompressedAssetBundle](BuildAssetBundleOptions.UncompressedAssetBundle.md) | Don't compress the data when creating the AssetBundle. |
| [DisableWriteTypeTree](BuildAssetBundleOptions.DisableWriteTypeTree.md) | Omits type information from the AssetBundle. |
| [ForceRebuildAssetBundle](BuildAssetBundleOptions.ForceRebuildAssetBundle.md) | Initiates a complete rebuild of AssetBundles. |
| [IgnoreTypeTreeChanges](BuildAssetBundleOptions.IgnoreTypeTreeChanges.md) | Ignore the type tree changes when doing the incremental build check. |
| [AppendHashToAssetBundleName](BuildAssetBundleOptions.AppendHashToAssetBundleName.md) | Appends the hash to the AssetBundle name. |
| [ChunkBasedCompression](BuildAssetBundleOptions.ChunkBasedCompression.md) | Use chunk-based LZ4 compression when creating the AssetBundle. |
| [StrictMode](BuildAssetBundleOptions.StrictMode.md) | Fails the build if any errors are reported during it. |
| [DryRunBuild](BuildAssetBundleOptions.DryRunBuild.md) | Performs a simulated build of AssetBundles without actually creating the files. |
| [DisableLoadAssetByFileName](BuildAssetBundleOptions.DisableLoadAssetByFileName.md) | Disables calling LoadAsset on Asset Bundles using only the file name. |
| [DisableLoadAssetByFileNameWithExtension](BuildAssetBundleOptions.DisableLoadAssetByFileNameWithExtension.md) | Prevents loading assets from Asset Bundles using the file name with its extension. |
| [AssetBundleStripUnityVersion](BuildAssetBundleOptions.AssetBundleStripUnityVersion.md) | Prevents the Unity Editor version from being recorded in the AssetBundle. |
| [UseContentHash](BuildAssetBundleOptions.UseContentHash.md) | Use the content of the asset bundle to calculate the hash. This feature is always enabled. |
| [StripUnatlasedSpriteCopies](BuildAssetBundleOptions.StripUnatlasedSpriteCopies.md) | Use to prevent duplicating a texture when it is referenced in multiple bundles. This would primarily happen with particle systems. The new behavior does not duplicate the texture if the sprite does not belong to an atlas. Using this flag is the desired behavior, but is not set by default for backwards compatability reasons. |
