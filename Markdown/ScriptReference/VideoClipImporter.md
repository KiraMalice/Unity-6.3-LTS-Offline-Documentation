---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VideoClipImporter.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VideoClipImporter.html"
source_sha256: ecb38e4c8009726356ce5b74dcde609e38731bee26cc720a58cd467dc452b784
---

# VideoClipImporter

class in
UnityEditor

/

Inherits from:[AssetImporter](AssetImporter.md)

## Declaration

```csharp

```

### Description

VideoClipImporter lets you modify [VideoClip](Video.VideoClip.md) import settings from Editor scripts.

See the **Movie File Format Support Notes** section in the [VideoPlayer](Video.VideoPlayer.md) class documentation for supported movie file formats and encoding guidelines.

### Properties

| Property | Description |
| --- | --- |
| [defaultTargetSettings](VideoClipImporter-defaultTargetSettings.md) | Default values for the platform-specific import settings. |
| [deinterlaceMode](VideoClipImporter-deinterlaceMode.md) | Images are deinterlaced during transcode. This tells the importer how to interpret fields in the source, if any. |
| [flipHorizontal](VideoClipImporter-flipHorizontal.md) | Apply a horizontal flip during import. |
| [flipVertical](VideoClipImporter-flipVertical.md) | Apply a vertical flip during import. |
| [frameCount](VideoClipImporter-frameCount.md) | Number of frames in the clip. |
| [frameRate](VideoClipImporter-frameRate.md) | Frame rate of the clip. |
| [importAudio](VideoClipImporter-importAudio.md) | Import audio tracks from source file. |
| [isPlayingPreview](VideoClipImporter-isPlayingPreview.md) | Whether the preview is currently playing. |
| [keepAlpha](VideoClipImporter-keepAlpha.md) | Whether to keep the alpha from the source into the transcoded clip. |
| [outputFileSize](VideoClipImporter-outputFileSize.md) | Size in bytes of the file once imported. |
| [pixelAspectRatioDenominator](VideoClipImporter-pixelAspectRatioDenominator.md) | Denominator of the pixel aspect ratio (num:den). |
| [pixelAspectRatioNumerator](VideoClipImporter-pixelAspectRatioNumerator.md) | Numerator of the pixel aspect ratio (num:den). |
| [sourceAudioTrackCount](VideoClipImporter-sourceAudioTrackCount.md) | Number of audio tracks in the source file. |
| [sourceFileSize](VideoClipImporter-sourceFileSize.md) | Size in bytes of the file before importing. |
| [sourceHasAlpha](VideoClipImporter-sourceHasAlpha.md) | True if the source file has a channel for per-pixel transparency. |
| [sRGBClip](VideoClipImporter-sRGBClip.md) | Whether the imported clip contains sRGB color data. |
| [transcodeSkipped](VideoClipImporter-transcodeSkipped.md) | Returns true if transcoding was skipped during import, false otherwise. (Read Only)When VideoImporterTargetSettings.enableTranscoding is set to true, the resulting transcoding operation done at import time may be quite long, up to many hours depending on source resolution and content duration. An option to skip this process is offered in the asset import progress bar. When skipped, the transcoding instead provides a non-transcoded verision of the asset. However, the importer settings stay intact so this property can be inspected to detect the incoherence with the generated artifact.Re-importing without stopping the transcode process, or with transcode turned off, causes this property to become false. |

### Public Methods

| Method | Description |
| --- | --- |
| [ClearTargetSettings](VideoClipImporter.ClearTargetSettings.md) | Clears the platform-specific import settings for the specified platform and reverts them to the default settings. |
| [Equals](VideoClipImporter.Equals.md) | Performs a value comparison with another VideoClipImporter. |
| [GetPreviewTexture](VideoClipImporter.GetPreviewTexture.md) | Returns a texture with the transcoded clip's current frame. Returns frame 0 when not playing, and frame at current time when playing. |
| [GetResizeHeight](VideoClipImporter.GetResizeHeight.md) | Get the resulting height of the resize operation for the specified resize mode. |
| [GetResizeModeName](VideoClipImporter.GetResizeModeName.md) | Get the full name of the resize operation for the specified resize mode. |
| [GetResizeWidth](VideoClipImporter.GetResizeWidth.md) | Get the resulting width of the resize operation for the specified resize mode. |
| [GetSourceAudioChannelCount](VideoClipImporter.GetSourceAudioChannelCount.md) | Number of audio channels in the specified source track. |
| [GetSourceAudioSampleRate](VideoClipImporter.GetSourceAudioSampleRate.md) | Sample rate of the specified audio track. |
| [GetTargetSettings](VideoClipImporter.GetTargetSettings.md) | Returns the platform-specific import settings for the specified platform. |
| [PlayPreview](VideoClipImporter.PlayPreview.md) | Starts preview playback. |
| [SetTargetSettings](VideoClipImporter.SetTargetSettings.md) | Sets the platform-specific import settings for the specified platform. |
| [StopPreview](VideoClipImporter.StopPreview.md) | Stops preview playback. |

### Inherited Members

### Properties

| Property | Description |
| --- | --- |
| [assetBundleName](AssetImporter-assetBundleName.md) | Get or set the AssetBundle name. |
| [assetBundleVariant](AssetImporter-assetBundleVariant.md) | Get or set the AssetBundle variant. |
| [assetPath](AssetImporter-assetPath.md) | The path name of the asset for this importer. (Read Only) |
| [importSettingsMissing](AssetImporter-importSettingsMissing.md) | The value is true when no meta file is provided with the imported asset. |
| [userData](AssetImporter-userData.md) | Get or set any user data. |
| [hideFlags](Object-hideFlags.md) | Controls whether the object is hidden, saved with the scene, and editable by the user. |
| [name](Object-name.md) | The name of the object. |

### Public Methods

| Method | Description |
| --- | --- |
| [AddRemap](AssetImporter.AddRemap.md) | Map a sub-asset from an imported asset (such as an FBX file) to an external Asset of the same type. |
| [GetExternalObjectMap](AssetImporter.GetExternalObjectMap.md) | Gets a copy of the external object map used by the AssetImporter. |
| [RemoveRemap](AssetImporter.RemoveRemap.md) | Removes an item from the map of external objects. |
| [SaveAndReimport](AssetImporter.SaveAndReimport.md) | Save asset importer settings if asset importer is dirty. |
| [SetAssetBundleNameAndVariant](AssetImporter.SetAssetBundleNameAndVariant.md) | Set the AssetBundle name and variant. |
| [SupportsRemappedAssetType](AssetImporter.SupportsRemappedAssetType.md) | Checks if the AssetImporter supports remapping the given asset type. |
| [GetHashCode](Object.GetHashCode.md) | Returns the hash code for the object. |
| [GetInstanceID](Object.GetInstanceID.md) | Gets the instance ID of the object. |
| [ToString](Object.ToString.md) | Returns the name of the object. |

### Static Methods

| Method | Description |
| --- | --- |
| [GetAtPath](AssetImporter.GetAtPath.md) | Retrieves the asset importer for the asset at path. |
| [GetImportLog](AssetImporter.GetImportLog.md) | Retrieves logs generated during the import of the asset at path. |
| [Destroy](Object.Destroy.md) | Removes a GameObject, component, or asset. |
| [DestroyImmediate](Object.DestroyImmediate.md) | Destroys the specified object immediately. Use with caution and in Edit mode only. |
| [DontDestroyOnLoad](Object.DontDestroyOnLoad.md) | Do not destroy the target Object when loading a new Scene. |
| [FindAnyObjectByType](Object.FindAnyObjectByType.md) | Retrieves any active loaded object of Type T. |
| [FindFirstObjectByType](Object.FindFirstObjectByType.md) | Retrieves the first active loaded object of Type type. |
| [FindObjectsByType](Object.FindObjectsByType.md) | Retrieves a list of all loaded objects of Type type and sorts the results according to sortMode. |
| [Instantiate](Object.Instantiate.md) | Clones the object original and returns the clone. |
| [InstantiateAsync](Object.InstantiateAsync.md) | Captures a snapshot of the original object that's related to another GameObject and obtains an AsyncInstantiateOperation instance of the resulting objects. |

### Operators

| Operator | Description |
| --- | --- |
| [bool](Object-operator_Object.md) | Determines whether the object exists. |
| [operator !=](Object-operator_ne.md) | Compares if two objects refer to a different object. |
| [operator ==](Object-operator_eq.md) | Compares two object references to see if they refer to the same object. |
