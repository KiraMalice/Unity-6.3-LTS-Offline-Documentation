---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TrueTypeFontImporter.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TrueTypeFontImporter.html"
source_sha256: f2be88b0de7045d80809355037b9cd3612ad7d21fac9f91f18fc528c4ad95c87
---

# TrueTypeFontImporter

class in
UnityEditor

/

Inherits from:[AssetImporter](AssetImporter.md)

## Declaration

```csharp

```

### Description

AssetImporter for importing Fonts.

### Properties

| Property | Description |
| --- | --- |
| [ascentCalculationMode](TrueTypeFontImporter-ascentCalculationMode.md) | Calculation mode for determining font's ascent. |
| [characterPadding](TrueTypeFontImporter-characterPadding.md) | Border pixels added to character images for padding. This is useful if you want to render text using a shader which needs to render outside of the character area (like an outline shader). |
| [characterSpacing](TrueTypeFontImporter-characterSpacing.md) | Spacing between character images in the generated texture in pixels. This is useful if you want to render text using a shader which samples pixels outside of the character area (like an outline shader). |
| [customCharacters](TrueTypeFontImporter-customCharacters.md) | A custom set of characters to be included in the Font Texture. |
| [fontNames](TrueTypeFontImporter-fontNames.md) | An array of font names, to be used when includeFontData is set to false. |
| [fontReferences](TrueTypeFontImporter-fontReferences.md) | References to other fonts to be used looking for fallbacks. |
| [fontRenderingMode](TrueTypeFontImporter-fontRenderingMode.md) | Font rendering mode to use for this font. |
| [fontSize](TrueTypeFontImporter-fontSize.md) | Font size to use for importing the characters. |
| [fontTextureCase](TrueTypeFontImporter-fontTextureCase.md) | Use this to adjust which characters should be imported. |
| [fontTTFName](TrueTypeFontImporter-fontTTFName.md) | The internal font name of the TTF file. |
| [includeFontData](TrueTypeFontImporter-includeFontData.md) | If this is enabled, the actual font will be embedded into the asset for Dynamic fonts. |
| [shouldRoundAdvanceValue](TrueTypeFontImporter-shouldRoundAdvanceValue.md) | Set this property to true if you want to round the internal advance width of the font to the nearest integer. |

### Public Methods

| Method | Description |
| --- | --- |
| [GenerateEditableFont](TrueTypeFontImporter.GenerateEditableFont.md) | Create an editable copy of the font asset at path. |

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
