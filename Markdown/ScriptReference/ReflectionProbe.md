---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ReflectionProbe.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ReflectionProbe.html"
source_sha256: d3711714c6b2a32ad58700b27e1988169e3e34fd06485679e237b8a2f4b6cee8
---

# ReflectionProbe

class in
UnityEngine

/

Inherits from:[Behaviour](Behaviour.md)

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

[Switch to Manual](../Manual/class-ReflectionProbe.md "Go to ReflectionProbe Component in the Manual")

## Declaration

```csharp

```

### Description

The reflection probe is used to capture the surroundings into a texture which is passed to the shaders and used for reflections.

The properties are an exact match for the values shown in the Inspector.  
  
This class is a script interface for a [reflection probe](../Manual/class-ReflectionProbe.md) component.  
  
Reflection probes are usually just created in the Editor, but sometimes you might want to create a reflection probe from a script:

```csharp
using UnityEngine;
using UnityEditor;

public class ProbeCreator
{
    [MenuItem("ReflectionProbe/CreateRealtimeProbe")]
    public static void RealtimeProbe()
    {
        // Add a GameObject with a ReflectionProbe component
        GameObject probeGameObject = new GameObject("Realtime Reflection Probe");
        ReflectionProbe probeComponent = probeGameObject.AddComponent<ReflectionProbe>();
        
        // The probe will contribute to reflections inside a box of size 10x10x10 centered on the position of the probe
        probeComponent.size = new Vector3(10, 10, 10);

        // Set the type to realtime and refresh the probe every frame
        probeComponent.mode = UnityEngine.Rendering.ReflectionProbeMode.Realtime;
        probeComponent.refreshMode = UnityEngine.Rendering.ReflectionProbeRefreshMode.EveryFrame;
    }
}
```

### Static Properties

| Property | Description |
| --- | --- |
| [defaultTexture](ReflectionProbe-defaultTexture.md) | The surface texture of the default reflection probe that captures the environment contribution. Read only. |
| [defaultTextureHDRDecodeValues](ReflectionProbe-defaultTextureHDRDecodeValues.md) | HDR decode values of the default reflection probe texture. |

### Properties

| Property | Description |
| --- | --- |
| [backgroundColor](ReflectionProbe-backgroundColor.md) | The color with which the texture of reflection probe will be cleared. |
| [bakedTexture](ReflectionProbe-bakedTexture.md) | Reference to the baked texture of the reflection probe's surrounding. |
| [blendDistance](ReflectionProbe-blendDistance.md) | Distance around probe used for blending (used in deferred probes). |
| [bounds](ReflectionProbe-bounds.md) | The probe's world space axis-aligned bounding box in which the probe can contribute to reflections (Read Only). |
| [boxProjection](ReflectionProbe-boxProjection.md) | Should this reflection probe use box projection? |
| [center](ReflectionProbe-center.md) | The center of the probe's bounding box in which the probe can contribute to reflections. The center is relative to the position of the probe. |
| [clearFlags](ReflectionProbe-clearFlags.md) | How the reflection probe clears the background. |
| [cullingMask](ReflectionProbe-cullingMask.md) | This is used to render parts of the reflecion probe's surrounding selectively. |
| [customBakedTexture](ReflectionProbe-customBakedTexture.md) | Reference to the baked texture of the reflection probe's surrounding. Use this to assign custom reflection texture. |
| [farClipPlane](ReflectionProbe-farClipPlane.md) | The far clipping plane distance when rendering the probe. |
| [hdr](ReflectionProbe-hdr.md) | Should this reflection probe use HDR rendering? |
| [importance](ReflectionProbe-importance.md) | Reflection probe importance. |
| [intensity](ReflectionProbe-intensity.md) | The intensity modifier that is applied to the texture of reflection probe in the shader. |
| [mode](ReflectionProbe-mode.md) | Should reflection probe texture be generated in the Editor (ReflectionProbeMode.Baked) or should probe use custom specified texure (ReflectionProbeMode.Custom)? |
| [nearClipPlane](ReflectionProbe-nearClipPlane.md) | The near clipping plane distance when rendering the probe. |
| [realtimeTexture](ReflectionProbe-realtimeTexture.md) | Reference to the real-time texture of the reflection probe's surroundings. Use this to assign a RenderTexture to use for real-time reflection. |
| [refreshMode](ReflectionProbe-refreshMode.md) | Sets the way the probe will refresh.Additional resources: ReflectionProbeRefreshMode. |
| [renderDynamicObjects](ReflectionProbe-renderDynamicObjects.md) | Specifies whether Unity should render non-static GameObjects into the Reflection Probe. If you set this to true, Unity renders non-static GameObjects into the Reflection Probe. If you set this to false, Unity does not render non-static GameObjects into the Reflection Probe. Unity only takes this property into account if the Reflection Probe's Type is Custom. |
| [resolution](ReflectionProbe-resolution.md) | Resolution of the underlying reflection texture in pixels. |
| [shadowDistance](ReflectionProbe-shadowDistance.md) | Shadow drawing distance when rendering the probe. |
| [size](ReflectionProbe-size.md) | The size of the probe's bounding box in which the probe can contribute to reflections. The size is in world space. |
| [texture](ReflectionProbe-texture.md) | Texture which is passed to the shader of the objects in the vicinity of the reflection probe (Read Only). |
| [textureHDRDecodeValues](ReflectionProbe-textureHDRDecodeValues.md) | HDR decode values of the reflection probe texture. |
| [timeSlicingMode](ReflectionProbe-timeSlicingMode.md) | Sets this probe time-slicing modeAdditional resources: ReflectionProbeTimeSlicingMode. |

### Public Methods

| Method | Description |
| --- | --- |
| [IsFinishedRendering](ReflectionProbe.IsFinishedRendering.md) | Checks if a probe has finished a time-sliced render. |
| [RenderProbe](ReflectionProbe.RenderProbe.md) | Refreshes the probe's cubemap. |
| [Reset](ReflectionProbe.Reset.md) | Revert all ReflectionProbe parameters to default. |

### Static Methods

| Method | Description |
| --- | --- |
| [BlendCubemap](ReflectionProbe.BlendCubemap.md) | Utility method to blend 2 cubemaps into a target render texture. |
| [UpdateCachedState](ReflectionProbe.UpdateCachedState.md) | Updates the culling system with the ReflectionProbe's current state. This ensures that Unity correctly culls the ReflectionProbe during rendering if you implement your own runtime reflection system. |

### Events

| Event | Description |
| --- | --- |
| [defaultReflectionSet](ReflectionProbe-defaultReflectionSet.md) | Adds a delegate to get notifications when the default specular Cubemap is changed. |
| [defaultReflectionTexture](ReflectionProbe-defaultReflectionTexture.md) | Adds a delegate to get notifications when the default specular Cubemap is changed. |
| [reflectionProbeChanged](ReflectionProbe-reflectionProbeChanged.md) | Adds a delegate to get notifications when a Reflection Probe is added to a Scene or removed from a Scene. |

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
