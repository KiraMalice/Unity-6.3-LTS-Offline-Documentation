---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MeshRenderer.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MeshRenderer.html"
source_sha256: 873f991de8a38e0fccd0aee195336497b35371399fada4a211afbf9337344d83
---

# MeshRenderer

class in
UnityEngine

/

Inherits from:[Renderer](Renderer.md)

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

[Switch to Manual](../Manual/class-MeshRenderer.md "Go to MeshRenderer Component in the Manual")

## Declaration

```csharp

```

### Description

Renders the mesh from the [MeshFilter](MeshFilter.md) component on the same GameObject.

This component requires a [MeshFilter](MeshFilter.md) to be attached to the same [GameObject](GameObject.md). When the component is active, it renders the [Mesh](Mesh.md) specified in the [MeshFilter](MeshFilter.md), including any submeshes.  
  
You can disable the [MeshRenderer](MeshRenderer.md) to make the GameObject invisible.  
  
To render deformable meshes, use the [SkinnedMeshRenderer](SkinnedMeshRenderer.md) component instead.  
  
Additional resources: [MeshFilter](MeshFilter.md), [Mesh](Mesh.md).  
  
The following code sample creates 10 randomly-colored renderers at random positions in the scene. To use it, attach it to a GameObject and run the project.

```csharp
using UnityEngine;
public class PlaceRandomCubes : MonoBehaviour
{
    void Start()
    {
        Mesh cubeMesh = Resources.GetBuiltinResource<Mesh>("Cube.fbx");

        for (int i = 0; i < 10; i++)
        {
            // Create a GameObject at a random position
            GameObject go = new GameObject();
            go.transform.position = Random.insideUnitSphere * 10;

            // Add a MeshFilter to supply the mesh data
            MeshFilter filter = go.AddComponent<MeshFilter>();
            filter.sharedMesh = cubeMesh;

            // Add a MeshRenderer to render the mesh, and assign a random color
            MeshRenderer meshRenderer = go.AddComponent<MeshRenderer>();
            meshRenderer.material.color = Random.ColorHSV();
        }
    }
}
```

### Properties

| Property | Description |
| --- | --- |
| [additionalVertexStreams](MeshRenderer-additionalVertexStreams.md) | Vertex attributes in this mesh will override or add attributes of the primary mesh in the MeshRenderer. |
| [enlightenVertexStream](MeshRenderer-enlightenVertexStream.md) | Vertex attributes that override the primary mesh when the MeshRenderer uses lightmaps in the Realtime Global Illumination system. |
| [globalIlluminationMeshLod](MeshRenderer-globalIlluminationMeshLod.md) | Mesh LOD to use for Global Illumination. |
| [receiveGI](MeshRenderer-receiveGI.md) | Determines how the object will receive global illumination. (Editor only) |
| [scaleInLightmap](MeshRenderer-scaleInLightmap.md) | Specifies the relative lightmap resolution of this object. (Editor only) |
| [stitchLightmapSeams](MeshRenderer-stitchLightmapSeams.md) | When enabled, seams in baked lightmaps will get smoothed. (Editor only) |
| [subMeshStartIndex](MeshRenderer-subMeshStartIndex.md) | Index of the first sub-mesh to use from the Mesh associated with this MeshRenderer (Read Only). |

### Public Methods

| Method | Description |
| --- | --- |
| [GetShaderUserValue](MeshRenderer.GetShaderUserValue.md) | Returns the custom value assigned to this renderer. |
| [SetShaderUserValue](MeshRenderer.SetShaderUserValue.md) | Assign a custom value to this renderer. |

### Inherited Members

### Properties

| Property | Description |
| --- | --- |
| [gameObject](Component-gameObject.md) | The game object this component is attached to. A component is always attached to a game object. |
| [tag](Component-tag.md) | The tag of this game object. |
| [transform](Component-transform.md) | The Transform attached to this GameObject. |
| [transformHandle](Component-transformHandle.md) | The TransformHandle of this GameObject. |
| [hideFlags](Object-hideFlags.md) | Controls whether the object is hidden, saved with the scene, and editable by the user. |
| [name](Object-name.md) | The name of the object. |
| [allowOcclusionWhenDynamic](Renderer-allowOcclusionWhenDynamic.md) | Controls if dynamic occlusion culling should be performed for this renderer. |
| [bounds](Renderer-bounds.md) | The bounding box of the renderer in world space. |
| [enabled](Renderer-enabled.md) | Makes the rendered 3D object visible if enabled. |
| [forceMeshLod](Renderer-forceMeshLod.md) | Force a specific Mesh LOD level for this renderer if the mesh has Mesh LODs. If the value is -1, Unity uses the default Mesh LOD selection method. |
| [forceRenderingOff](Renderer-forceRenderingOff.md) | Allows turning off rendering for a specific component. |
| [isLOD0](Renderer-isLOD0.md) | Is the renderer the first LOD level in its group. |
| [isPartOfStaticBatch](Renderer-isPartOfStaticBatch.md) | Indicates whether the renderer is part of a static batch with other renderers. |
| [isVisible](Renderer-isVisible.md) | Is this renderer visible in any camera? (Read Only) |
| [lightmapIndex](Renderer-lightmapIndex.md) | The index of the baked lightmap applied to this renderer. |
| [lightmapScaleOffset](Renderer-lightmapScaleOffset.md) | The UV scale & offset used for a lightmap. |
| [lightProbeProxyVolumeOverride](Renderer-lightProbeProxyVolumeOverride.md) | If set, the Renderer will use the Light Probe Proxy Volume component attached to the source GameObject. |
| [lightProbeUsage](Renderer-lightProbeUsage.md) | The light probe interpolation type. |
| [localBounds](Renderer-localBounds.md) | The bounding box of the renderer in local space. |
| [localToWorldMatrix](Renderer-localToWorldMatrix.md) | Matrix that transforms a point from local space into world space (Read Only). |
| [LODGroup](Renderer.LODGroup.md) | The LODGroup for this Renderer. |
| [material](Renderer-material.md) | Returns the first instantiated Material assigned to the renderer. |
| [materials](Renderer-materials.md) | Returns all the instantiated materials of this object. |
| [meshLodSelectionBias](Renderer-meshLodSelectionBias.md) | Bias to add to the calculated value when selecting a Mesh LOD level. |
| [motionVectorGenerationMode](Renderer-motionVectorGenerationMode.md) | Specifies the mode for motion vector rendering. |
| [probeAnchor](Renderer-probeAnchor.md) | If set, Renderer will use this Transform's position to find the light or reflection probe. |
| [rayTracingAccelerationStructureBuildFlags](Renderer-rayTracingAccelerationStructureBuildFlags.md) | The flags Unity uses when it builds acceleration structures associated with geometry used by renderers. |
| [rayTracingAccelerationStructureBuildFlagsOverride](Renderer-rayTracingAccelerationStructureBuildFlagsOverride.md) | Whether to override the default build flags specified when creating a RayTracingAccelerationStructure. |
| [rayTracingMode](Renderer-rayTracingMode.md) | Describes how this renderer is updated for ray tracing. |
| [realtimeLightmapIndex](Renderer-realtimeLightmapIndex.md) | The index of the real-time lightmap applied to this renderer. |
| [realtimeLightmapScaleOffset](Renderer-realtimeLightmapScaleOffset.md) | The UV scale & offset used for a real-time lightmap. |
| [receiveShadows](Renderer-receiveShadows.md) | Does this object receive shadows? |
| [reflectionProbeUsage](Renderer-reflectionProbeUsage.md) | Should reflection probes be used for this Renderer? |
| [rendererPriority](Renderer-rendererPriority.md) | This value sorts renderers by priority. Lower values are rendered first and higher values are rendered last. |
| [renderingLayerMask](Renderer-renderingLayerMask.md) | Determines which rendering layer this renderer lives on, if you use a scriptable render pipeline. |
| [shadowCastingMode](Renderer-shadowCastingMode.md) | Does this object cast shadows? |
| [sharedMaterial](Renderer-sharedMaterial.md) | The shared material of this object. |
| [sharedMaterials](Renderer-sharedMaterials.md) | All the shared materials of this object. |
| [sortingLayerID](Renderer-sortingLayerID.md) | Unique ID of the Renderer's sorting layer. |
| [sortingLayerName](Renderer-sortingLayerName.md) | Name of the Renderer's sorting layer. |
| [sortingOrder](Renderer-sortingOrder.md) | Renderer's order within a sorting layer. |
| [staticShadowCaster](Renderer-staticShadowCaster.md) | Is this renderer a static shadow caster? |
| [worldToLocalMatrix](Renderer-worldToLocalMatrix.md) | Matrix that transforms a point from world space into local space (Read Only). |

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
| [GetClosestReflectionProbes](Renderer.GetClosestReflectionProbes.md) | Returns an array of closest reflection probes with weights, weight shows how much influence the probe has on the renderer, this value is also used when blending between reflection probes occur. |
| [GetMaterials](Renderer.GetMaterials.md) | Returns all the instantiated materials of this object. |
| [GetPropertyBlock](Renderer.GetPropertyBlock.md) | Get per-Renderer or per-Material property block. |
| [GetSharedMaterials](Renderer.GetSharedMaterials.md) | Returns all the shared materials of this object. |
| [HasPropertyBlock](Renderer.HasPropertyBlock.md) | Returns true if the Renderer has a material property block attached via SetPropertyBlock. |
| [ResetBounds](Renderer.ResetBounds.md) | Reset custom world space bounds. |
| [ResetLocalBounds](Renderer.ResetLocalBounds.md) | Reset custom local space bounds. |
| [SetMaterials](Renderer.SetMaterials.md) | Assigns the shared materials of this renderer using the list of materials provided. |
| [SetPropertyBlock](Renderer.SetPropertyBlock.md) | Lets you set or clear per-renderer or per-material parameter overrides. |
| [SetSharedMaterials](Renderer.SetSharedMaterials.md) | Assigns the shared materials of this renderer using the list of materials provided. |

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

### Messages

| Message | Description |
| --- | --- |
| [OnBecameInvisible](Renderer.OnBecameInvisible.md) | OnBecameInvisible is called when the object is no longer visible by any camera. |
| [OnBecameVisible](Renderer.OnBecameVisible.md) | OnBecameVisible is called when the object became visible by any camera. |
