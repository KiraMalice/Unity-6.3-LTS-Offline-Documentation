---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SketchUpImporter.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SketchUpImporter.html"
source_sha256: b188a497c430d7c28d2c1b3f85a88f338124022e75009c76c2277cef6fa42e04
---

# SketchUpImporter

class in
UnityEditor

/

Inherits from:[ModelImporter](ModelImporter.md)

[Switch to Manual](../Manual/class-SketchUpImporter.md "Go to SketchUpImporter Component in the Manual")

## Declaration

```csharp

```

### Description

Derives from AssetImporter to handle importing of SketchUp files.

From the SketchUpImporter, you can access certain properties that are extracted from the SketchUp file.  
  
The following is an example of showing the geo coordinate extracted from the SketchUp file.

```csharp
using UnityEngine;
using UnityEditor;

public class SketchUpUtility
{
    public static void ShowGeoCoordinate(GameObject go)
    {
        string assetPath = AssetDatabase.GetAssetPath(go); // get asset path
        // get SketchUpImporter
        SketchUpImporter importer = AssetImporter.GetAtPath(assetPath) as SketchUpImporter;
        if (importer == null)
        {
            Debug.Log("This object is not imported by SketchUpImporter");
            return;
        }

        Debug.Log(string.Format("Lat:{0} Long:{1} NorthCorrection:{2}", importer.latitude, importer.longitude, importer.northCorrection));
    }
}
```

### Properties

| Property | Description |
| --- | --- |
| [latitude](SketchUpImporter-latitude.md) | Retrieves the latitude Geo Coordinate imported from the SketchUp file. |
| [longitude](SketchUpImporter-longitude.md) | Retrieves the longitude Geo Coordinate imported from the SketchUp file. |
| [northCorrection](SketchUpImporter-northCorrection.md) | Retrieves the north correction value imported from the SketchUp file. |

### Public Methods

| Method | Description |
| --- | --- |
| [GetDefaultCamera](SketchUpImporter.GetDefaultCamera.md) | The default camera or the camera of the active Scene which the SketchUp file was saved with. |
| [GetScenes](SketchUpImporter.GetScenes.md) | The method returns an array of SketchUpImportScene which represents SketchUp scenes. |

### Inherited Members

### Properties

| Property | Description |
| --- | --- |
| [assetBundleName](AssetImporter-assetBundleName.md) | Get or set the AssetBundle name. |
| [assetBundleVariant](AssetImporter-assetBundleVariant.md) | Get or set the AssetBundle variant. |
| [assetPath](AssetImporter-assetPath.md) | The path name of the asset for this importer. (Read Only) |
| [importSettingsMissing](AssetImporter-importSettingsMissing.md) | The value is true when no meta file is provided with the imported asset. |
| [userData](AssetImporter-userData.md) | Get or set any user data. |
| [addCollider](ModelImporter-addCollider.md) | Add mesh colliders to imported meshes. |
| [animationCompression](ModelImporter-animationCompression.md) | Animation compression setting. |
| [animationPositionError](ModelImporter-animationPositionError.md) | Allowed error of animation position compression. |
| [animationRotationError](ModelImporter-animationRotationError.md) | Allowed error of animation rotation compression. |
| [animationScaleError](ModelImporter-animationScaleError.md) | Allowed error of animation scale compression. |
| [animationType](ModelImporter-animationType.md) | Animator generation mode. |
| [animationWrapMode](ModelImporter-animationWrapMode.md) | The default wrap mode for the generated animation clips. |
| [autoGenerateAvatarMappingIfUnspecified](ModelImporter-autoGenerateAvatarMappingIfUnspecified.md) | Generate auto mapping if no avatarSetup is provided when importing humanoid animation. |
| [avatarSetup](ModelImporter-avatarSetup.md) | The Avatar generation of the imported model. |
| [bakeAxisConversion](ModelImporter-bakeAxisConversion.md) | Computes the axis conversion on geometry and animation for Models defined in an axis system that differs from Unity's (left handed, Z forward, Y-up). When enabled, Unity transforms the geometry and animation data in order to convert the axis. When disabled, Unity transforms the root GameObject of the hierarchy in order to convert the axis. |
| [bakeIK](ModelImporter-bakeIK.md) | Bake Inverse Kinematics (IK) when importing. |
| [clipAnimations](ModelImporter-clipAnimations.md) | Animation clips to split animation into. Additional resources: ModelImporterClipAnimation. |
| [defaultClipAnimations](ModelImporter-defaultClipAnimations.md) | Generate a list of all default animation clip based on TakeInfo. |
| [extraExposedTransformPaths](ModelImporter-extraExposedTransformPaths.md) | Animation optimization setting. |
| [extraUserProperties](ModelImporter-extraUserProperties.md) | A list of default FBX properties to treat as user properties during OnPostprocessGameObjectWithUserProperties. |
| [fileScale](ModelImporter-fileScale.md) | Scaling factor used when useFileScale is set to true (Read-only). |
| [generateAnimations](ModelImporter-generateAnimations.md) | Animation generation options. |
| [generateMeshLods](ModelImporter-generateMeshLods.md) | If true, Unity generates Mesh LOD levels for this mesh during import. |
| [generateSecondaryUV](ModelImporter-generateSecondaryUV.md) | Generate secondary UV set for lightmapping. |
| [globalScale](ModelImporter-globalScale.md) | Global scale factor for importing. |
| [humanDescription](ModelImporter-humanDescription.md) | The human description that is used to generate an Avatar during the import process. |
| [humanoidOversampling](ModelImporter-humanoidOversampling.md) | Controls how much oversampling is used when importing humanoid animations for retargeting. |
| [importAnimatedCustomProperties](ModelImporter-importAnimatedCustomProperties.md) | Import animated custom properties from file. |
| [importAnimation](ModelImporter-importAnimation.md) | Import animation from file. |
| [importBlendShapeDeformPercent](ModelImporter-importBlendShapeDeformPercent.md) | Import BlendShapes deform percent. |
| [importBlendShapeNormals](ModelImporter-importBlendShapeNormals.md) | Blend shape normal import options. |
| [importBlendShapes](ModelImporter-importBlendShapes.md) | Controls import of BlendShapes. |
| [importCameras](ModelImporter-importCameras.md) | Controls import of cameras. Basic properties like field of view, near plane distance and far plane distance can be animated. |
| [importConstraints](ModelImporter-importConstraints.md) | Import animation constraints. |
| [importedTakeInfos](ModelImporter-importedTakeInfos.md) | Generates the list of all imported take. |
| [importLights](ModelImporter-importLights.md) | Controls import of lights. Note that because light are defined differently in DCC tools, some light types or properties may not be exported. Basic properties like color and intensity can be animated. |
| [importNormals](ModelImporter-importNormals.md) | Vertex normal import options. |
| [importTangents](ModelImporter-importTangents.md) | Vertex tangent import options. |
| [importVisibility](ModelImporter-importVisibility.md) | Use visibility properties to enable or disable MeshRenderer components. |
| [indexFormat](ModelImporter-indexFormat.md) | Format of the imported mesh index buffer data. |
| [isBakeIKSupported](ModelImporter-isBakeIKSupported.md) | Is Bake Inverse Kinematics (IK) supported by this importer. |
| [isReadable](ModelImporter-isReadable.md) | Are mesh vertices and indices accessible from script? |
| [isTangentImportSupported](ModelImporter-isTangentImportSupported.md) | Is import of tangents supported by this importer. |
| [isUseFileUnitsSupported](ModelImporter-isUseFileUnitsSupported.md) | Is useFileUnits supported for this asset. |
| [keepQuads](ModelImporter-keepQuads.md) | If this is true, any quad faces that exist in the mesh data before it is imported are kept as quads instead of being split into two triangles, for the purposes of tessellation. Set this to false to disable this behavior. |
| [materialImportMode](ModelImporter-materialImportMode.md) | Material creation options. |
| [materialLocation](ModelImporter-materialLocation.md) | Material import location options. |
| [materialName](ModelImporter-materialName.md) | Material naming setting. |
| [materialSearch](ModelImporter-materialSearch.md) | Existing material search setting. |
| [maxBonesPerVertex](ModelImporter-maxBonesPerVertex.md) | The maximum number of bones per vertex stored in this mesh data. |
| [maximumMeshLod](ModelImporter-maximumMeshLod.md) | The maximum LOD level index after which the mesh generation stops. |
| [meshCompression](ModelImporter-meshCompression.md) | Mesh compression setting. |
| [meshLodGenerationFlags](ModelImporter-meshLodGenerationFlags.md) | The importer uses these Mesh LOD generation flags if Mesh LOD generation is enabled for this mesh. |
| [meshOptimizationFlags](ModelImporter-meshOptimizationFlags.md) | Options to control the optimization of mesh data during asset import. |
| [minBoneWeight](ModelImporter-minBoneWeight.md) | Minimum bone weight to keep. |
| [motionNodeName](ModelImporter-motionNodeName.md) | The path of the transform used to generation the motion of the animation. |
| [normalCalculationMode](ModelImporter-normalCalculationMode.md) | Normal generation options for ModelImporter. |
| [normalSmoothingAngle](ModelImporter-normalSmoothingAngle.md) | Smoothing angle (in degrees) for calculating normals. |
| [normalSmoothingSource](ModelImporter-normalSmoothingSource.md) | Source of smoothing information for calculation of normals. |
| [optimizeBones](ModelImporter-optimizeBones.md) | Only import bones where they are connected to vertices. |
| [optimizeGameObjects](ModelImporter-optimizeGameObjects.md) | Animation optimization setting. |
| [optimizeMeshPolygons](ModelImporter-optimizeMeshPolygons.md) | Optimize the order of polygons in the mesh to make better use of the GPUs internal caches to improve rendering performance. |
| [optimizeMeshVertices](ModelImporter-optimizeMeshVertices.md) | Optimize the order of vertices in the mesh to make better use of the GPUs internal caches to improve rendering performance. |
| [preserveHierarchy](ModelImporter-preserveHierarchy.md) | If true, always create an explicit Prefab root. Otherwise, if the model has a single root, it is reused as the Prefab root. |
| [referencedClips](ModelImporter-referencedClips.md) | Returns the matching referenced clip assets for this model. |
| [removeConstantScaleCurves](ModelImporter-removeConstantScaleCurves.md) | Removes constant animation curves with values identical to the object initial scale value. |
| [resampleCurves](ModelImporter-resampleCurves.md) | If set to false, the importer will not resample curves when possible. Read more about animation curve resampling.Notes:- Some unsupported FBX features (such as PreRotation or PostRotation on transforms) will override this setting. In these situations, animation curves will still be resampled even if the setting is disabled. For best results, avoid using PreRotation, PostRotation and GetRotationPivot.- This option was introduced in Version 5.3. Prior to this version, Unity's import behaviour was as if this option was always enabled. Therefore enabling the option gives the same behaviour as pre-5.3 animation import. |
| [searchTexturesGlobally](ModelImporter-searchTexturesGlobally.md) | Controls whether the importer searches the entire project for textures. |
| [secondaryUVAngleDistortion](ModelImporter-secondaryUVAngleDistortion.md) | Threshold for angle distortion (in degrees) when generating secondary UV. |
| [secondaryUVAreaDistortion](ModelImporter-secondaryUVAreaDistortion.md) | Threshold for area distortion when generating secondary UV. |
| [secondaryUVHardAngle](ModelImporter-secondaryUVHardAngle.md) | Hard angle (in degrees) for generating secondary UV. |
| [secondaryUVMarginMethod](ModelImporter-secondaryUVMarginMethod.md) | Method to use for handling margins when generating secondary UV. |
| [secondaryUVMinLightmapResolution](ModelImporter-secondaryUVMinLightmapResolution.md) | The minimum lightmap resolution in texels per unit that the associated model is expected to have. |
| [secondaryUVMinObjectScale](ModelImporter-secondaryUVMinObjectScale.md) | The minimum object scale that the associated model is expected to have. |
| [secondaryUVPackMargin](ModelImporter-secondaryUVPackMargin.md) | Margin to be left between charts when packing secondary UV. |
| [skinWeights](ModelImporter-skinWeights.md) | Skin weights import options. |
| [sortHierarchyByName](ModelImporter-sortHierarchyByName.md) | Sorts the gameObject hierarchy by name. |
| [sourceAvatar](ModelImporter-sourceAvatar.md) | Imports the HumanDescription from the given Avatar. |
| [strictVertexDataChecks](ModelImporter-strictVertexDataChecks.md) | Enables strict checks on imported vertex data. |
| [swapUVChannels](ModelImporter-swapUVChannels.md) | Swap primary and secondary UV channels when importing. |
| [transformPaths](ModelImporter-transformPaths.md) | Generates the list of all imported Transforms. |
| [useFileScale](ModelImporter-useFileScale.md) | Use FileScale when importing. |
| [useFileUnits](ModelImporter-useFileUnits.md) | Detect file units and import as 1FileUnit=1UnityUnit, otherwise it will import as 1cm=1UnityUnit. |
| [useSRGBMaterialColor](ModelImporter-useSRGBMaterialColor.md) | When disabled, imported material albedo colors are converted to gamma space. This property should be disabled when using linear color space in Player rendering settings. The default value is true. |
| [weldVertices](ModelImporter-weldVertices.md) | Combine vertices that share the same position in space. |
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
| [CreateDefaultMaskForClip](ModelImporter.CreateDefaultMaskForClip.md) | Creates a mask that matches the model hierarchy, and applies it to the provided ModelImporterClipAnimation. |
| [ExtractTextures](ModelImporter.ExtractTextures.md) | Extracts the embedded textures from a model file (such as FBX or SketchUp). |
| [SearchAndRemapMaterials](ModelImporter.SearchAndRemapMaterials.md) | Search the project for matching materials and use them instead of the internal materials. |
| [GetHashCode](Object.GetHashCode.md) | Returns the hash code for the object. |
| [GetInstanceID](Object.GetInstanceID.md) | Gets the instance ID of the object. |
| [ToString](Object.ToString.md) | Returns the name of the object. |

### Static Methods

| Method | Description |
| --- | --- |
| [GetAtPath](AssetImporter.GetAtPath.md) | Retrieves the asset importer for the asset at path. |
| [GetImportLog](AssetImporter.GetImportLog.md) | Retrieves logs generated during the import of the asset at path. |
| [GetReferencedClipsForModelPath](ModelImporter.GetReferencedClipsForModelPath.md) | Returns all the referenced clips matching the given model name. |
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
