---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Terrain.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Terrain.html"
source_sha256: 13497c397c6fcbf63ce1916b55527674c174aa7068d442c3929772fc2c62e92a
---

# Terrain

class in
UnityEngine

/

Inherits from:[Behaviour](Behaviour.md)

/

Implemented in:[UnityEngine.TerrainModule](UnityEngine.TerrainModule.md)

## Declaration

```csharp

```

### Description

The Terrain component renders the terrain.

### Static Properties

| Property | Description |
| --- | --- |
| [activeTerrain](Terrain-activeTerrain.md) | The active Terrain. This is a convenient function to get to the main Terrain in the Scene. |
| [activeTerrains](Terrain-activeTerrains.md) | The active terrains in the Scene. |
| [compressedHolesFormat](Terrain-compressedHolesFormat.md) | Graphics format of the Terrain holes Texture when it is compressed. |
| [compressedHolesTextureFormat](Terrain-compressedHolesTextureFormat.md) | Texture format of the Terrain holes Texture when it is compressed. |
| [heightmapFormat](Terrain-heightmapFormat.md) | Graphics format of the Terrain heightmap. |
| [heightmapRenderTextureFormat](Terrain-heightmapRenderTextureFormat.md) | RenderTextureFormat of the terrain heightmap. |
| [holesFormat](Terrain-holesFormat.md) | Graphics format of the Terrain holes Texture when it is not compressed. |
| [holesRenderTextureFormat](Terrain-holesRenderTextureFormat.md) | Render texture format of the Terrain holes Texture. |
| [normalmapFormat](Terrain-normalmapFormat.md) | Graphics format of the Terrain normal map texture. |
| [normalmapRenderTextureFormat](Terrain-normalmapRenderTextureFormat.md) | Render texture format of the Terrain normal map texture. |
| [normalmapTextureFormat](Terrain-normalmapTextureFormat.md) | Texture format of the Terrain normal map texture. |

### Properties

| Property | Description |
| --- | --- |
| [allowAutoConnect](Terrain-allowAutoConnect.md) | Specifies if the terrain tile will be automatically connected to adjacent tiles. |
| [bakeLightProbesForTrees](Terrain-bakeLightProbesForTrees.md) | Whether to bake an array of internal light probes for Tree Editor trees (Editor only). |
| [basemapDistance](Terrain-basemapDistance.md) | Heightmap patches beyond basemap distance will use a precomputed low res basemap. |
| [bottomNeighbor](Terrain-bottomNeighbor.md) | Terrain bottom neighbor. |
| [collectDetailPatches](Terrain-collectDetailPatches.md) | Collect detail patches from memory. |
| [deringLightProbesForTrees](Terrain-deringLightProbesForTrees.md) | Removes ringing from light probes on Tree Editor trees (Editor only). |
| [detailObjectDensity](Terrain-detailObjectDensity.md) | Density of detail objects. |
| [detailObjectDistance](Terrain-detailObjectDistance.md) | Detail objects will be displayed up to this distance. |
| [drawHeightmap](Terrain-drawHeightmap.md) | Indicates whether Unity draws the Terrain geometry itself. |
| [drawInstanced](Terrain-drawInstanced.md) | Set to true to enable the terrain instance renderer. The default value is false. |
| [drawTreesAndFoliage](Terrain-drawTreesAndFoliage.md) | Specify if terrain trees and details should be drawn. If disabled, this will also disable updates to renderer positions for trees and details. Tree and detail renderer positions will update again once this setting is re-enabled. |
| [editorRenderFlags](Terrain-editorRenderFlags.md) | Controls what part of the terrain should be rendered. |
| [enableHeightmapLODFrustumCulling](Terrain-enableHeightmapLODFrustumCulling.md) | Controls frustum culling for the terrain heightmap LOD system. |
| [enableHeightmapRayTracing](Terrain-enableHeightmapRayTracing.md) | When this options is enabled, Terrain heightmap geometries will be added in acceleration structures used for Ray Tracing. |
| [groupingID](Terrain-groupingID.md) | Grouping ID for auto connect. |
| [heightmapMaximumLOD](Terrain-heightmapMaximumLOD.md) | Limits the Terrain's maximum rendering resolution. |
| [heightmapMinimumLODSimplification](Terrain-heightmapMinimumLODSimplification.md) | Limits how simplified the rendered terrain can be. |
| [heightmapPixelError](Terrain-heightmapPixelError.md) | An approximation of how many pixels the terrain will pop in the worst case when switching lod. |
| [ignoreQualitySettings](Terrain-ignoreQualitySettings.md) | When enabled, the terrain ignores the terrain overrides set in the QualitySettings. |
| [keepUnusedRenderingResources](Terrain-keepUnusedRenderingResources.md) | Defines whether Unity frees per-Camera rendering resources for the Terrain when those resources aren't in use after a certain number of frames. |
| [leftNeighbor](Terrain-leftNeighbor.md) | The Terrain tile to the left, which is in the negative X direction. |
| [lightmapIndex](Terrain-lightmapIndex.md) | The index of the baked lightmap applied to this terrain. |
| [lightmapScaleOffset](Terrain-lightmapScaleOffset.md) | The UV scale & offset used for a baked lightmap. |
| [materialTemplate](Terrain-materialTemplate.md) | The custom material Unity uses to render the Terrain. |
| [normalmapTexture](Terrain-normalmapTexture.md) | Returns the normal map texture computed from sampling the heightmap. It is only used when terrain is rendered using instancing. |
| [patchBoundsMultiplier](Terrain-patchBoundsMultiplier.md) | Set the terrain bounding box scale. |
| [preserveTreePrototypeLayers](Terrain-preserveTreePrototypeLayers.md) | Allows you to specify how Unity chooses the layer for tree instances. |
| [realtimeLightmapIndex](Terrain-realtimeLightmapIndex.md) | The index of the realtime lightmap applied to this terrain. |
| [realtimeLightmapScaleOffset](Terrain-realtimeLightmapScaleOffset.md) | The UV scale & offset used for a realtime lightmap. |
| [reflectionProbeUsage](Terrain-reflectionProbeUsage.md) | How reflection probes are used for terrain. See ReflectionProbeUsage. |
| [renderingLayerMask](Terrain-renderingLayerMask.md) | Determines which rendering layers the Terrain renderer lives on. |
| [rightNeighbor](Terrain-rightNeighbor.md) | The Terrain tile to the left, which is in the positive X direction. |
| [shadowCastingMode](Terrain-shadowCastingMode.md) | Allows you to set the shadow casting mode for the terrain. |
| [terrainData](Terrain-terrainData.md) | The Terrain Data that stores heightmaps, terrain textures, detail meshes and trees. |
| [topNeighbor](Terrain-topNeighbor.md) | Terrain top neighbor. |
| [treeBillboardDistance](Terrain-treeBillboardDistance.md) | Distance from the camera where trees will be rendered as billboards only. |
| [treeCrossFadeLength](Terrain-treeCrossFadeLength.md) | Total distance delta that trees will use to transition from billboard orientation to mesh orientation. |
| [treeDistance](Terrain-treeDistance.md) | The maximum distance at which trees are rendered. |
| [treeLODBiasMultiplier](Terrain-treeLODBiasMultiplier.md) | The multiplier to the current LOD bias used for rendering LOD trees (i.e. SpeedTree trees). |
| [treeMaximumFullLODCount](Terrain-treeMaximumFullLODCount.md) | Maximum number of trees rendered at full LOD. |
| [treeMotionVectorModeOverride](Terrain-treeMotionVectorModeOverride.md) | The motion vector rendering mode for all SpeedTree models painted on the terrain. |

### Public Methods

| Method | Description |
| --- | --- |
| [AddTreeInstance](Terrain.AddTreeInstance.md) | Adds a tree instance to the terrain. |
| [Flush](Terrain.Flush.md) | Flushes any change done in the terrain so it takes effect. |
| [GetClosestReflectionProbes](Terrain.GetClosestReflectionProbes.md) | Fills the list with reflection probes whose AABB intersects with terrain's AABB. Their weights are also provided. Weight shows how much influence the probe has on the terrain, and is used when the blending between multiple reflection probes occurs. |
| [GetKeepUnusedCameraRenderingResources](Terrain.GetKeepUnusedCameraRenderingResources.md) | Each Camera has its own KeepUnusedRenderingResources setting, which is false by default. Unity uses this per-Camera setting in combination with the Terrain's overall KeepUnusedRenderingResources setting. If either setting is true, Unity preserves all rendering resources regardless of how long they've remained unused. |
| [GetPosition](Terrain.GetPosition.md) | Get the world space position of the terrain. |
| [GetSplatMaterialPropertyBlock](Terrain.GetSplatMaterialPropertyBlock.md) | Get the previously set splat material properties by copying to the dest MaterialPropertyBlock object. |
| [SampleHeight](Terrain.SampleHeight.md) | Samples the height at the given position defined in world space, relative to the Terrain space. |
| [SetKeepUnusedCameraRenderingResources](Terrain.SetKeepUnusedCameraRenderingResources.md) | Defines whether Unity cleans up rendering resources for a given Camera during garbage collection. |
| [SetNeighbors](Terrain.SetNeighbors.md) | Lets you set up the connection between neighboring Terrain tiles. This ensures LOD matches up on neighboring Terrain tiles. |
| [SetSplatMaterialPropertyBlock](Terrain.SetSplatMaterialPropertyBlock.md) | Set the additional material properties when rendering the terrain heightmap using the splat material. |

### Static Methods

| Method | Description |
| --- | --- |
| [CreateTerrainGameObject](Terrain.CreateTerrainGameObject.md) | Creates a Terrain including collider from TerrainData. |
| [GetActiveTerrains](Terrain.GetActiveTerrains.md) | Populates a List of Terrains with the active Terrains in the Scene. |
| [SetConnectivityDirty](Terrain.SetConnectivityDirty.md) | Marks the current connectivity status as invalid. |

### Inherited Members

### Properties

| Property | Description |
| --- | --- |
| [enabled](Behaviour-enabled.md) | True if this Behaviour is enabled, otherwise false. |
| [isActiveAndEnabled](Behaviour-isActiveAndEnabled.md) | Checks whether a component is enabled, attached to a GameObject that is active in the hierarchy, and the component's OnEnable has been called. |
| [gameObject](Component-gameObject.md) | The game object this component is attached to. A component is always attached to a game object. |
| [tag](Component-tag.md) | The tag of this game object. |
| [transform](Component-transform.md) | The Transform attached to this GameObject. |
| [transformHandle](Component-transformHandle.md) | The TransformHandle of this GameObject. |
| [hideFlags](Object-hideFlags.md) | Controls whether the object is hidden, saved with the scene, and editable by the user. |
| [name](Object-name.md) | The name of the object. |

### Public Methods

| Method | Description |
| --- | --- |
| [BroadcastMessage](Component.BroadcastMessage.md) | Calls the method named methodName on every MonoBehaviour in this game object or any of its children. |
| [CompareTag](Component.CompareTag.md) | Checks the GameObject's tag against the defined tag. |
| [GetComponent](Component.GetComponent.md) | Gets a reference to a component of type T on the same GameObject as the component specified. |
| [GetComponentInChildren](Component.GetComponentInChildren.md) | Gets a reference to a component of type T on the same GameObject as the component specified, or any child of the GameObject. |
| [GetComponentIndex](Component.GetComponentIndex.md) | Gets the index of the component on its parent GameObject. |
| [GetComponentInParent](Component.GetComponentInParent.md) | Gets a reference to a component of type T on the same GameObject as the component specified, or any parent of the GameObject. |
| [GetComponents](Component.GetComponents.md) | Gets references to all components of type T on the same GameObject as the component specified. |
| [GetComponentsInChildren](Component.GetComponentsInChildren.md) | Gets references to all components of type T on the same GameObject as the component specified, and any child of the GameObject. |
| [GetComponentsInParent](Component.GetComponentsInParent.md) | Gets references to all components of type T on the same GameObject as the component specified, and any parent of the GameObject. |
| [SendMessage](Component.SendMessage.md) | Calls the method named methodName on every MonoBehaviour in this game object. |
| [SendMessageUpwards](Component.SendMessageUpwards.md) | Calls the method named methodName on every MonoBehaviour in this game object and on every ancestor of the behaviour. |
| [TryGetComponent](Component.TryGetComponent.md) | Gets the component of the specified type, if it exists. |
| [GetHashCode](Object.GetHashCode.md) | Returns the hash code for the object. |
| [GetInstanceID](Object.GetInstanceID.md) | Gets the instance ID of the object. |
| [ToString](Object.ToString.md) | Returns the name of the object. |

### Static Methods

| Method | Description |
| --- | --- |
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
