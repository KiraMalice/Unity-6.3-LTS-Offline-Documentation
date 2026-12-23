---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystemRenderer.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystemRenderer.html"
source_sha256: a201f9ae2da8bc194cdc33db6342d833c5170019f141ccfffb2a2a5771759d7e
---

# ParticleSystemRenderer

class in
UnityEngine

/

Inherits from:[Renderer](Renderer.md)

/

Implemented in:[UnityEngine.ParticleSystemModule](UnityEngine.ParticleSystemModule.md)

## Declaration

```csharp

```

### Description

Use this class to render particles on to the screen.

### Properties

| Property | Description |
| --- | --- |
| [activeTrailVertexStreamsCount](ParticleSystemRenderer-activeTrailVertexStreamsCount.md) | The number of currently active custom trail vertex streams. |
| [activeVertexStreamsCount](ParticleSystemRenderer-activeVertexStreamsCount.md) | The number of currently active custom vertex streams. |
| [alignment](ParticleSystemRenderer-alignment.md) | Control the direction that particles face. |
| [allowRoll](ParticleSystemRenderer-allowRoll.md) | Allow billboard particles to roll around their z-axis. |
| [applyActiveColorSpace](ParticleSystemRenderer-applyActiveColorSpace.md) | Set whether colors will be converted appropriately before being passed to the GPU when using Linear Rendering. |
| [cameraVelocityScale](ParticleSystemRenderer-cameraVelocityScale.md) | How much do the particles stretch depending on the Camera's speed. |
| [enableGPUInstancing](ParticleSystemRenderer-enableGPUInstancing.md) | Enables GPU Instancing on platforms that support it. |
| [flip](ParticleSystemRenderer-flip.md) | Flip a percentage of the particles, along each axis. |
| [freeformStretching](ParticleSystemRenderer-freeformStretching.md) | Enables freeform stretching behavior. |
| [lengthScale](ParticleSystemRenderer-lengthScale.md) | How much are the particles stretched in their direction of motion, defined as the length of the particle compared to its width. |
| [maskInteraction](ParticleSystemRenderer-maskInteraction.md) | Specifies how the Particle System Renderer interacts with SpriteMask. |
| [maxParticleSize](ParticleSystemRenderer-maxParticleSize.md) | Clamp the maximum particle size. |
| [mesh](ParticleSystemRenderer-mesh.md) | The Mesh that the particle uses instead of a billboarded Texture. |
| [meshCount](ParticleSystemRenderer-meshCount.md) | The number of Meshes the system uses for particle rendering. |
| [meshDistribution](ParticleSystemRenderer-meshDistribution.md) | Specifies how the system randomly assigns meshes to particles. |
| [minParticleSize](ParticleSystemRenderer-minParticleSize.md) | Clamp the minimum particle size. |
| [normalDirection](ParticleSystemRenderer-normalDirection.md) | Specifies how to calculate lighting for the billboard. |
| [pivot](ParticleSystemRenderer-pivot.md) | Modify the pivot point used for rotating particles. |
| [renderMode](ParticleSystemRenderer-renderMode.md) | Specifies how the system draws particles. |
| [rotateWithStretchDirection](ParticleSystemRenderer-rotateWithStretchDirection.md) | Rotate the particles based on the direction they are stretched in. This is added on top of other particle rotation. |
| [shadowBias](ParticleSystemRenderer-shadowBias.md) | Apply a shadow bias to prevent self-shadowing artifacts. The specified value is the proportion of the particle size. |
| [sortingFudge](ParticleSystemRenderer-sortingFudge.md) | Biases Particle System sorting amongst other transparencies. |
| [sortMode](ParticleSystemRenderer-sortMode.md) | Specifies how to sort particles within a system. |
| [supportsMeshInstancing](ParticleSystemRenderer-supportsMeshInstancing.md) | Determines whether the Particle System can be rendered using GPU Instancing. |
| [trailMaterial](ParticleSystemRenderer-trailMaterial.md) | Set the Material that the TrailModule uses to attach trails to particles. |
| [velocityScale](ParticleSystemRenderer-velocityScale.md) | Specifies how much particles stretch depending on their velocity. |

### Public Methods

| Method | Description |
| --- | --- |
| [BakeMesh](ParticleSystemRenderer.BakeMesh.md) | Creates a snapshot of ParticleSystemRenderer and stores it in a mesh. |
| [BakeTexture](ParticleSystemRenderer.BakeTexture.md) | Creates a snapshot of ParticleSystemRenderer and stores it in a Texture2D. |
| [BakeTrailsMesh](ParticleSystemRenderer.BakeTrailsMesh.md) | Creates a snapshot of ParticleSystem Trails and stores them in a mesh. |
| [BakeTrailsTexture](ParticleSystemRenderer.BakeTrailsTexture.md) | Creates a snapshot of ParticleSystem Trails and stores them in a Texture2D. |
| [GetActiveTrailVertexStreams](ParticleSystemRenderer.GetActiveTrailVertexStreams.md) | Queries which trail Vertex Shader streams are enabled on the ParticleSystemRenderer. |
| [GetActiveVertexStreams](ParticleSystemRenderer.GetActiveVertexStreams.md) | Queries which Vertex Shader streams are enabled on the ParticleSystemRenderer. |
| [GetMeshes](ParticleSystemRenderer.GetMeshes.md) | Gets the array of Meshes to use when selecting particle meshes. |
| [GetMeshWeightings](ParticleSystemRenderer.GetMeshWeightings.md) | Gets the array of Mesh weightings to use when randomly selecting particle meshes. |
| [SetActiveTrailVertexStreams](ParticleSystemRenderer.SetActiveTrailVertexStreams.md) | Enables a set of Vertex Shader streams on the ParticleSystemRenderer for particle trails. |
| [SetActiveVertexStreams](ParticleSystemRenderer.SetActiveVertexStreams.md) | Enables a set of Vertex Shader streams on the ParticleSystemRenderer. |
| [SetMeshes](ParticleSystemRenderer.SetMeshes.md) | Sets the Meshes that the ParticleSystemRenderer uses to display particles when the ParticleSystemRenderer.renderMode is set to ParticleSystemRenderMode.Mesh. |
| [SetMeshWeightings](ParticleSystemRenderer.SetMeshWeightings.md) | Sets the weights that the ParticleSystemRenderer uses to assign Meshes to particles. |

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
