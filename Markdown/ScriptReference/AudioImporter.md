---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AudioImporter.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AudioImporter.html"
source_sha256: a923054e2ed0b1309bca4c9840b8c497c634e16b5881510e5b0d0c133c77ae23
---

# AudioImporter

class in
UnityEditor

/

Inherits from:[AssetImporter](AssetImporter.md)

## Declaration

```csharp

```

### Description

Use this class to modify [AudioClip](AudioClip.md) import settings from editor scripts.

Use these settings to ensure all or a subset of your audio files have the same import settings. You can also edit these settings in the [Audio Clip](../Manual/class-AudioClip.md) Inspector.   
  
Additional resources: [AudioClip](AudioClip.md)

```csharp
// This script adds a new menu item to the Unity Editor. Select the menu item to change the settings of and reimport audio from a certain folder. 

using UnityEditor;
using UnityEngine; 

public class AudioImporterExample
{
    // Creates a new menu item in Unity Editor. 
    [MenuItem("Tools/Reimport sounds with new settings")]
    public static void SetAllToAmbisonic()
    {
        // Put the audio that you want to change in this directory. 
        string folderPath = "Assets/Sounds";

        // Find all AudioClip assets in the specified folder.
        string[] guids = AssetDatabase.FindAssets("t:AudioClip", new[] { folderPath });

        foreach (string guid in guids)
        {
            // Get the paths to the audio clips. 
            string assetPath = AssetDatabase.GUIDToAssetPath(guid);

            // Get the AudioImporter for this audio clip.
            AudioImporter importer = AssetImporter.GetAtPath(assetPath) as AudioImporter;
            if (importer != null)
            {
                // Change the importer settings. 
                importer.ambisonic = true;
                importer.loadInBackground = true; 
                importer.forceToMono = false;
                // Reimport the asset to apply changes.
                AssetDatabase.ImportAsset(assetPath, ImportAssetOptions.ForceUpdate); 
                Debug.Log($"Changed '{assetPath}' settings.");
             }
        }
    }
}
```

### Properties

| Property | Description |
| --- | --- |
| [ambisonic](AudioImporter-ambisonic.md) | Enable this property to treat the audio clip as ambisonic. |
| [defaultSampleSettings](AudioImporter-defaultSampleSettings.md) | The default sample settings for the AudioClip importer. |
| [forceToMono](AudioImporter-forceToMono.md) | Force audioclips to mono sound type, so all audio plays through a single channel. |
| [loadInBackground](AudioImporter-loadInBackground.md) | Corresponding to the "Load In Background" flag in the AudioClip inspector, when this flag is set, the loading of the clip will happen delayed without blocking the main thread. |

### Public Methods

| Method | Description |
| --- | --- |
| [ClearSampleSettingOverride](AudioImporter.ClearSampleSettingOverride.md) | Clears the sample settings override for the given platform. |
| [ContainsSampleSettingsOverride](AudioImporter.ContainsSampleSettingsOverride.md) | Returns whether the sample settings for a specified build target are currently overridden. |
| [GetOverrideSampleSettings](AudioImporter.GetOverrideSampleSettings.md) | Return the current override settings for the given platform. |
| [SetOverrideSampleSettings](AudioImporter.SetOverrideSampleSettings.md) | Sets the override sample settings for the given platform. |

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
