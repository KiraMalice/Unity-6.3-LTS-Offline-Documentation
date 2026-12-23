---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetBundleLoadResult.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetBundleLoadResult.html"
source_sha256: 5b293ab332780c4ccd893c60652394c90b5b495fc8d88c1879330279f98965b8
---

# AssetBundleLoadResult

enumeration

## Declaration

```csharp

```

### Description

The result of an Asset Bundle Load or Recompress Operation.

### Properties

| Property | Description |
| --- | --- |
| [Success](AssetBundleLoadResult.Success.md) | The operation completed successfully. |
| [Cancelled](AssetBundleLoadResult.Cancelled.md) | The operation was cancelled. |
| [NotMatchingCrc](AssetBundleLoadResult.NotMatchingCrc.md) | The decompressed Asset data did not match the precomputed CRC. This may suggest that the AssetBundle did not download correctly. |
| [FailedCache](AssetBundleLoadResult.FailedCache.md) | The Asset Bundle was not successfully cached. |
| [NotValidAssetBundle](AssetBundleLoadResult.NotValidAssetBundle.md) | This does not appear to be a valid Asset Bundle. |
| [NoSerializedData](AssetBundleLoadResult.NoSerializedData.md) | The Asset Bundle does not contain any serialized data. It may be empty, or corrupt. |
| [NotCompatible](AssetBundleLoadResult.NotCompatible.md) | The AssetBundle is incompatible with this version of Unity. |
| [AlreadyLoaded](AssetBundleLoadResult.AlreadyLoaded.md) | The Asset Bundle is already loaded. |
| [FailedRead](AssetBundleLoadResult.FailedRead.md) | Failed to read the Asset Bundle file. |
| [FailedDecompression](AssetBundleLoadResult.FailedDecompression.md) | Failed to decompress the Asset Bundle. |
| [FailedWrite](AssetBundleLoadResult.FailedWrite.md) | Failed to write to the file system. |
| [FailedDeleteRecompressionTarget](AssetBundleLoadResult.FailedDeleteRecompressionTarget.md) | The target path given for the Recompression operation could not be deleted for swap with recompressed bundle file. |
| [RecompressionTargetIsLoaded](AssetBundleLoadResult.RecompressionTargetIsLoaded.md) | The target path given for the Recompression operation is an Archive that is currently loaded. |
| [RecompressionTargetExistsButNotArchive](AssetBundleLoadResult.RecompressionTargetExistsButNotArchive.md) | The target path given for the Recompression operation exists but is not an Archive container. |
