---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Build.BuildPlayerContext.AddAdditionalPathToStreamingAssets.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Build.BuildPlayerContext.AddAdditionalPathToStreamingAssets.html"
source_sha256: 54842f9938fd3ba63703cd0bd531f3f3d31b0ac2144bb47541aa8126a4317bcf
---

# [BuildPlayerContext](Build.BuildPlayerContext.md).AddAdditionalPathToStreamingAssets

## Declaration

```csharp
public void AddAdditionalPathToStreamingAssets(string directoryOrFile,
string pathInStreamingAssets);
```

### Parameters

| Parameter | Description |
| --- | --- |
| directoryOrFile | Path representing an existing file or directory. If the path doesn't exist, this function throws a FileNotFoundException. |
| pathInStreamingAssets | The path within the StreamingAssets folder at which to place the additional assets. If null, the file or directory is placed directly in the StreamingAssets folder. |

### Description

Add additional streaming assets to the built player data. For example, you can include AssetBundles or other streaming assets without first putting them in the project StreamingAssets folder.

You can add a single file or an entire directory.  
  
If a file or directory with the same destination path has already been added to the BuildPlayerContext, then this function throws an ArgumentException.  
  
If a file or directory with the same destination path already exists in the project, an exception is thrown later in the build process.
