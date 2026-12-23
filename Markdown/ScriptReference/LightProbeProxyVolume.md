---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LightProbeProxyVolume.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LightProbeProxyVolume.html"
source_sha256: 74f1401de1fab07ce12336f0c9e9c45678ac89ec618ac753d9e12356c9f4cb7b
---

# LightProbeProxyVolume

class in
UnityEngine

/

Inherits from:[Behaviour](Behaviour.md)

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

[Switch to Manual](../Manual/class-LightProbeProxyVolume.md "Go to LightProbeProxyVolume Component in the Manual")

## Declaration

```csharp

```

### Description

The Light Probe Proxy Volume component offers the possibility to use higher resolution lighting for large non-static GameObjects.

By default, a probe-lit Renderer receives lighting from a single Light Probe that is interpolated from the surrounding Light Probes in the Scene. Because of this, GameObjects have constant ambient lighting regardless of their position on the surface. The light has have a rotational gradient because it's using spherical harmonics, but it lacks a spatial gradient. This is more noticeable on larger GameObjects and Particle Systems. The lighting across the GameObject matches the lighting at the anchor point, and if the GameObject straddles a lighting gradient, parts of the GameObject will look incorrect.  
  
This component will generate a 3D grid of interpolated Light Probes inside a bounding volume. The resolution of the grid can be user-specified. The spherical harmonics coefficients of the interpolated Light Probes are updated into 3D textures, which are sampled at render time to compute the contribution to the diffuse ambient lighting. This adds a spatial gradient to probe-lit GameObjects.  
  
Additional resources: [Light Probes](../Manual/LightProbes.md).

### Static Properties

| Property | Description |
| --- | --- |
| [isFeatureSupported](LightProbeProxyVolume-isFeatureSupported.md) | Checks if Light Probe Proxy Volumes are supported. |

### Properties

| Property | Description |
| --- | --- |
| [boundingBoxMode](LightProbeProxyVolume-boundingBoxMode.md) | The bounding box mode for generating the 3D grid of interpolated Light Probes. |
| [boundsGlobal](LightProbeProxyVolume-boundsGlobal.md) | The world-space bounding box in which the 3D grid of interpolated Light Probes is generated. |
| [dataFormat](LightProbeProxyVolume-dataFormat.md) | The texture data format used by the Light Probe Proxy Volume 3D texture. |
| [gridResolutionX](LightProbeProxyVolume-gridResolutionX.md) | The 3D grid resolution on the x-axis. |
| [gridResolutionY](LightProbeProxyVolume-gridResolutionY.md) | The 3D grid resolution on the y-axis. |
| [gridResolutionZ](LightProbeProxyVolume-gridResolutionZ.md) | The 3D grid resolution on the z-axis. |
| [originCustom](LightProbeProxyVolume-originCustom.md) | The local-space origin of the bounding box in which the 3D grid of interpolated Light Probes is generated. |
| [probeDensity](LightProbeProxyVolume-probeDensity.md) | Interpolated Light Probe density. |
| [probePositionMode](LightProbeProxyVolume-probePositionMode.md) | The mode in which the interpolated Light Probe positions are generated. |
| [qualityMode](LightProbeProxyVolume-qualityMode.md) | Determines how many Spherical Harmonics bands will be evaluated to compute the ambient color. |
| [refreshMode](LightProbeProxyVolume-refreshMode.md) | Sets the way the Light Probe Proxy Volume refreshes. |
| [resolutionMode](LightProbeProxyVolume-resolutionMode.md) | The resolution mode for generating the grid of interpolated Light Probes. |
| [sizeCustom](LightProbeProxyVolume-sizeCustom.md) | The size of the bounding box in which the 3D grid of interpolated Light Probes is generated. |

### Public Methods

| Method | Description |
| --- | --- |
| [Update](LightProbeProxyVolume.Update.md) | Triggers an update of the Light Probe Proxy Volume. |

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
