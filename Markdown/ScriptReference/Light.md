---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Light.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Light.html"
source_sha256: fff52700f6c74b425e9a169531304509c6bc8db796a93ea28b53e81c2ed57e60
---

# Light

class in
UnityEngine

/

Inherits from:[Behaviour](Behaviour.md)

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

[Switch to Manual](../Manual/class-Light.md "Go to Light Component in the Manual")

## Declaration

```csharp

```

### Description

Script interface for [light components](../Manual/class-Light.md).

Use this to control all aspects of Unity's lights. The properties are an exact match for the
values shown in the Inspector.  
  
 For more information about shadow maps, refer to [Shadow Mapping](../Manual/shadow-mapping.md).  
  
 Usually lights are just created in the editor, but sometimes you want to create a light from a script:

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        // Make a game object
        GameObject lightGameObject = new GameObject("The Light");

        // Add the light component
        Light lightComp = lightGameObject.AddComponent<Light>();

        // Set color and position
        lightComp.color = Color.blue;

        // Set the position (or any transform property)
        lightGameObject.transform.position = new Vector3(0, 5, 0);
    }
}
```

### Properties

| Property | Description |
| --- | --- |
| [areaSize](Light-areaSize.md) | The size of the area light. |
| [bakingOutput](Light-bakingOutput.md) | This property describes the output of the last Global Illumination bake. |
| [bounceIntensity](Light-bounceIntensity.md) | The multiplier that defines the strength of the bounce lighting. |
| [boundingSphereOverride](Light-boundingSphereOverride.md) | Bounding sphere used to override the regular light bounding sphere during culling. |
| [color](Light-color.md) | Specifies the color emitted by the light. |
| [colorTemperature](Light-colorTemperature.md) | The color temperature of the light. Correlated Color Temperature (abbreviated as CCT) is multiplied with the color filter when calculating the final color of a light source. The color temperature of the electromagnetic radiation emitted from an ideal black body is defined as its surface temperature in Kelvin. White is 6500K according to the D65 standard. A candle light is 1800K and a soft warm light bulb is 2700K. If you want to use colorTemperature, GraphicsSettings.lightsUseLinearIntensity and Light.useColorTemperature has to be enabled. Additional resources: GraphicsSettings.lightsUseLinearIntensity, GraphicsSettings.useColorTemperature. |
| [commandBufferCount](Light-commandBufferCount.md) | Number of command buffers set up on this light (Read Only). |
| [cookie](Light-cookie.md) | The cookie texture projected by the light. |
| [cookieSize2D](Light-cookieSize2D.md) | The size of a directional light's cookie. |
| [cullingMask](Light-cullingMask.md) | This is used to light certain objects in the Scene selectively. |
| [dilatedRange](Light-dilatedRange.md) | The maximum distance the emitted light might travel from the position of the light. This property does not apply to directional lights. |
| [enableSpotReflector](Light-enableSpotReflector.md) | Wether a Spot Light should simulate having a reflector. |
| [flare](Light-flare.md) | The flare asset to use for this light. |
| [forceVisible](Light-forceVisible.md) | Force a light to be visible even if outside the view frustum. |
| [innerSpotAngle](Light-innerSpotAngle.md) | The angle of the spot light's inner cone in degrees. |
| [intensity](Light-intensity.md) | The Intensity of a light is multiplied with the Light color. |
| [layerShadowCullDistances](Light-layerShadowCullDistances.md) | Per-light, per-layer shadow culling distances. Directional lights only. |
| [lightmapBakeType](Light-lightmapBakeType.md) | This property describes what part of a light's contribution can be baked (Editor only). |
| [lightShadowCasterMode](Light-lightShadowCasterMode.md) | Allows you to override the global Shadowmask Mode per light. Only use this with render pipelines that can handle per light Shadowmask modes. Incompatible with the legacy renderers. |
| [lightUnit](Light-lightUnit.md) | The unit Light.intensity should be displayed in. |
| [luxAtDistance](Light-luxAtDistance.md) | How far away to measure LightUnit.Lux from. |
| [range](Light-range.md) | The maximum distance that light travels from a point of emission. This property does not apply to directional lights. |
| [renderingLayerMask](Light-renderingLayerMask.md) | Determines which rendering LayerMask this Light affects. |
| [renderMode](Light-renderMode.md) | Controls how often the light's contribution is calculated during rendering. |
| [shadowAngle](Light-shadowAngle.md) | Controls the amount of artificial softening applied to the edges of shadows cast by directional lights (Editor only). |
| [shadowBias](Light-shadowBias.md) | Shadow mapping constant bias. |
| [shadowCustomResolution](Light-shadowCustomResolution.md) | The custom resolution of the shadow map. |
| [shadowMatrixOverride](Light-shadowMatrixOverride.md) | Matrix that overrides the regular light projection matrix during shadow culling. Unity uses this matrix if you set Light.useShadowMatrixOverride to true. |
| [shadowNearPlane](Light-shadowNearPlane.md) | Near plane value to use for shadow frustums. |
| [shadowNormalBias](Light-shadowNormalBias.md) | Shadow mapping normal-based bias. |
| [shadowRadius](Light-shadowRadius.md) | Controls the amount of artificial softening applied to the edges of shadows cast by the Point or Spot light (Editor only). |
| [shadowResolution](Light-shadowResolution.md) | The resolution of the shadow map. Change it to balance shadow visual quality and performance. |
| [shadows](Light-shadows.md) | Determines if this light will cast soft or hard shadows, or not cast shadows at all. |
| [shadowStrength](Light-shadowStrength.md) | Strength of light's shadows. |
| [spotAngle](Light-spotAngle.md) | The angle of the spot light's cone in degrees. |
| [type](Light-type.md) | The type of the light. |
| [useBoundingSphereOverride](Light-useBoundingSphereOverride.md) | Set to true to override light bounding sphere for culling. |
| [useColorTemperature](Light-useColorTemperature.md) | Set to true to use the color temperature. |
| [useShadowMatrixOverride](Light-useShadowMatrixOverride.md) | Set to true to enable custom matrix for culling during shadows. |
| [useViewFrustumForShadowCasterCull](Light-useViewFrustumForShadowCasterCull.md) | Whether to cull shadows for this Light when the Light is outside of the view frustum. |

### Public Methods

| Method | Description |
| --- | --- |
| [AddCommandBuffer](Light.AddCommandBuffer.md) | Add a command buffer to be executed at a specified place. |
| [AddCommandBufferAsync](Light.AddCommandBufferAsync.md) | Adds a command buffer to the GPU's async compute queues and executes that command buffer when graphics processing reaches a given point. |
| [GetCommandBuffers](Light.GetCommandBuffers.md) | Get command buffers to be executed at a specified place. |
| [RemoveAllCommandBuffers](Light.RemoveAllCommandBuffers.md) | Remove all command buffers set on this light. |
| [RemoveCommandBuffer](Light.RemoveCommandBuffer.md) | Remove command buffer from execution at a specified place. |
| [RemoveCommandBuffers](Light.RemoveCommandBuffers.md) | Remove command buffers from execution at a specified place. |
| [Reset](Light.Reset.md) | Revert all light parameters to default. |
| [SetLightDirty](Light.SetLightDirty.md) | Sets a light dirty to notify the light baking backends to update their internal light representation (Editor only). |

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
