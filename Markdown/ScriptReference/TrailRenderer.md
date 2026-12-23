---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TrailRenderer.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TrailRenderer.html"
source_sha256: 6faf5733e10b3239104e33606ed32a2880897efcaf06aec51f5577c5aa0d99f4
---

# TrailRenderer

class in
UnityEngine

/

Inherits from:[Renderer](Renderer.md)

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

[Switch to Manual](../Manual/class-TrailRenderer.md "Go to TrailRenderer Component in the Manual")

## Declaration

```csharp

```

### Description

Creates a visual trail of polygons that follows a GameObject's movement, useful for emphasizing motion or creating dynamic visual effects.

Use the Trail Renderer to tie an effect to a moving [GameObject](GameObject.md)’s position. Trail Renderers help create visual effects such as missile trails, weapon swing arcs, or highlighting the path of fast-moving objects. They provide a dynamic way to visually emphasize motion, making them useful for effects in action-oriented games or scenes with rapid object movement.  
  
The component works by storing the GameObject’s position at intervals defined by the [TrailRenderer.minVertexDistance](TrailRenderer-minVertexDistance.md) property and connecting these points to form a continuous ribbon-like trail. You can control the duration of the trail using the [TrailRenderer.time](TrailRenderer-time.md) property, and you can configure its appearance, including width and color gradients, using a [Material](Material.md).  
  
To control the trail effect, use the [TrailRenderer.Clear](TrailRenderer.Clear.md) method. This method instantly removes any existing trail segments and prevents the Trail Renderer from adding new points.  
  
Additional resources: [Transform](Transform.md), [Material](Material.md), [LineRenderer](LineRenderer.md), [TrailRenderer.Clear](TrailRenderer.Clear.md).  
  
The following code sample demonstrates how to attach a Trail Renderer to a moving GameObject and configure some of its basic properties. Attach this script to an empty GameObject in your scene.

```csharp
// Ensure the GameObject has a TrailRenderer component
using UnityEngine;

[RequireComponent(typeof(TrailRenderer))]
public class SimpleTrail : MonoBehaviour
{
    public float moveSpeed = 3.0f;
    public float circleRadius = 2.0f;

    private TrailRenderer trail;
    private float angle = 0f;

    void Start()
    {
        trail = GetComponent<TrailRenderer>();

        // Configure the trail's appearance
        trail.time = 1.5f;              // How long the trail lasts in seconds
        trail.startWidth = 0.3f;        // Width at the newest part of the trail
        trail.endWidth = 0f;            // Width at the oldest part of the trail

        // Set a color gradient (e.g., white fading to transparent red)
        Gradient gradient = new Gradient();
        gradient.SetKeys(
           // Color keys: White at the start, Red at the end
           new GradientColorKey[] { new GradientColorKey(Color.white, 0.0f), new GradientColorKey(Color.red, 1.0f) },
           // Alpha keys: Opaque at the start, Transparent at the end
           new GradientAlphaKey[] { new GradientAlphaKey(1.0f, 0.0f), new GradientAlphaKey(0.0f, 1.0f) }
        );
        trail.colorGradient = gradient;
        
        GameObject head = GameObject.CreatePrimitive(PrimitiveType.Sphere);
        Transform headTransform = head.GetComponent<Transform>();
        headTransform.SetParent(transform);
        headTransform.localPosition = Vector3.zero;
        headTransform.localScale = Vector3.one * 0.2f; 
    }

    void Update()
    {
        // Move the GameObject in a circle
        angle += moveSpeed * Time.deltaTime;
        float x = Mathf.Cos(angle) * circleRadius;
        float z = Mathf.Sin(angle) * circleRadius;
        transform.position = new Vector3(x, 0, z);
    }
}
```

### Properties

| Property | Description |
| --- | --- |
| [alignment](TrailRenderer-alignment.md) | Select whether the trail will face the camera, or the orientation of the Transform Component. |
| [applyActiveColorSpace](TrailRenderer-applyActiveColorSpace.md) | Set whether colors will be converted appropriately before being passed to the GPU when using Linear Rendering. |
| [autodestruct](TrailRenderer-autodestruct.md) | Does the GameObject of this Trail Renderer auto destruct? |
| [colorGradient](TrailRenderer-colorGradient.md) | Set the color gradient describing the color of the trail at various points along its length. |
| [emitting](TrailRenderer-emitting.md) | Creates trails when the GameObject moves. |
| [endColor](TrailRenderer-endColor.md) | Set the color at the end of the trail. |
| [endWidth](TrailRenderer-endWidth.md) | The width of the trail at the end of the trail. |
| [generateLightingData](TrailRenderer-generateLightingData.md) | Configures a trail to generate Normals and Tangents. With this data, Scene lighting can affect the trail via Normal Maps and the Unity Standard Shader, or your own custom-built Shaders. |
| [maskInteraction](TrailRenderer-maskInteraction.md) | Specifies how the TrailRenderer interacts with SpriteMask. |
| [minVertexDistance](TrailRenderer-minVertexDistance.md) | Set the minimum distance the trail can travel before a new vertex is added to it. |
| [numCapVertices](TrailRenderer-numCapVertices.md) | Set this to a value greater than 0, to get rounded corners on each end of the trail. |
| [numCornerVertices](TrailRenderer-numCornerVertices.md) | Set this to a value greater than 0, to get rounded corners between each segment of the trail. |
| [positionCount](TrailRenderer-positionCount.md) | Get the number of line segments in the trail. |
| [shadowBias](TrailRenderer-shadowBias.md) | Apply a shadow bias to prevent self-shadowing artifacts. The specified value is the proportion of the trail width at each segment. |
| [startColor](TrailRenderer-startColor.md) | Set the color at the start of the trail. |
| [startWidth](TrailRenderer-startWidth.md) | The width of the trail at the spawning point. |
| [textureMode](TrailRenderer-textureMode.md) | Choose whether the U coordinate of the trail texture is tiled or stretched. |
| [textureScale](TrailRenderer-textureScale.md) | A multiplier for the UV coordinates of the trail texture. |
| [time](TrailRenderer-time.md) | How long does the trail take to fade out. |
| [widthCurve](TrailRenderer-widthCurve.md) | Set the curve describing the width of the trail at various points along its length. |
| [widthMultiplier](TrailRenderer-widthMultiplier.md) | Set an overall multiplier that is applied to the TrailRenderer.widthCurve to get the final width of the trail. |

### Public Methods

| Method | Description |
| --- | --- |
| [AddPosition](TrailRenderer.AddPosition.md) | Adds a position to the trail. |
| [AddPositions](TrailRenderer.AddPositions.md) | Add an array of positions to the trail. |
| [BakeMesh](TrailRenderer.BakeMesh.md) | Creates a snapshot of TrailRenderer and stores it in mesh. |
| [Clear](TrailRenderer.Clear.md) | Removes all points from the TrailRenderer. Useful for restarting a trail from a new position. |
| [GetPosition](TrailRenderer.GetPosition.md) | Get the position of a vertex in the trail. |
| [GetPositions](TrailRenderer.GetPositions.md) | Get the positions of all vertices in the trail. |
| [GetVisiblePositions](TrailRenderer.GetVisiblePositions.md) | Get the visible positions of all vertices in the trail. |
| [SetPosition](TrailRenderer.SetPosition.md) | Set the position of a vertex in the trail. |
| [SetPositions](TrailRenderer.SetPositions.md) | Sets the positions of all vertices in the trail. |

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
