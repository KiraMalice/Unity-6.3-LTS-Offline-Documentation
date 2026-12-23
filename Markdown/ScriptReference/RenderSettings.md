---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/RenderSettings.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/RenderSettings.html"
source_sha256: 869f640f30d2ac51745fa5312fad11ae527803431a4dcf1a04054b88e06d60c4
---

# RenderSettings

class in
UnityEngine

/

Inherits from:[Object](Object.md)

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

The Render Settings contain values for a range of visual elements in your Scene, like fog and ambient light.

The properties of the Render Settings class can be adjusted both in the Unity Editor through the Lighting Window and using scripts at runtime.  
  
The Render Settings values are stored inside a scene, so changing the properties of this class will change the scene asset as well.  
  
When multiple scenes are loaded at a time, Unity uses the Render Settings from the active scene.  
  
The example below describes a component creating an axis-aligned zone that changes the color of the fog as the camera moves toward the zone.
Additional resources: [The Lighting window](../Manual/lighting-window.md).

```csharp
using UnityEngine;

public class FogZone : MonoBehaviour
{
    public Camera mainCamera;
    public Vector3 zoneCenter = Vector3.zero;
    public Vector3 zoneSize = new Vector3(10, 10, 10);
    public Color fogColorInside = Color.red;
    public Color fogColorOutside = Color.white;
    public float transitionRadius = 5.0f;

    Bounds zoneBounds;

    void Start()
    {
        // Create a bounds object based on the center and size of the zone
        zoneBounds = new Bounds(zoneCenter, zoneSize);
    }

    void Update()
    {
        if (mainCamera == null) return;

        // Calculate the closest point on the box to the camera
        Vector3 closestPoint = zoneBounds.ClosestPoint(mainCamera.transform.position);
        float distanceToZone = Vector3.Distance(mainCamera.transform.position, closestPoint);

        // Determine the interpolation factor based on the transition radius
        float t = Mathf.Clamp01(distanceToZone / transitionRadius);

        // Interpolate between the inside and outside fog colors
        RenderSettings.fogColor = Color.Lerp(fogColorInside, fogColorOutside, t);
    }
}
```

### Static Properties

| Property | Description |
| --- | --- |
| [ambientEquatorColor](RenderSettings-ambientEquatorColor.md) | Ambient lighting coming from the sides. |
| [ambientGroundColor](RenderSettings-ambientGroundColor.md) | Ambient lighting coming from below. |
| [ambientIntensity](RenderSettings-ambientIntensity.md) | Multiplier for the ambient light that Unity generates from the skybox. |
| [ambientLight](RenderSettings-ambientLight.md) | Flat ambient lighting color. |
| [ambientMode](RenderSettings-ambientMode.md) | Ambient lighting mode. |
| [ambientProbe](RenderSettings-ambientProbe.md) | An ambient probe that captures environment lighting. |
| [ambientSkyColor](RenderSettings-ambientSkyColor.md) | Ambient lighting coming from above. |
| [defaultReflectionMode](RenderSettings-defaultReflectionMode.md) | Default reflection mode. |
| [defaultReflectionResolution](RenderSettings-defaultReflectionResolution.md) | Cubemap resolution for default reflection. |
| [flareFadeSpeed](RenderSettings-flareFadeSpeed.md) | The fade speed of all flares in the Scene. |
| [flareStrength](RenderSettings-flareStrength.md) | The intensity of all flares in the Scene. |
| [fog](RenderSettings-fog.md) | Is fog enabled? |
| [fogColor](RenderSettings-fogColor.md) | The color of the fog. |
| [fogDensity](RenderSettings-fogDensity.md) | The density of the exponential fog. |
| [fogEndDistance](RenderSettings-fogEndDistance.md) | The ending distance of linear fog. |
| [fogMode](RenderSettings-fogMode.md) | Fog mode to use. |
| [fogStartDistance](RenderSettings-fogStartDistance.md) | The starting distance of linear fog. |
| [haloStrength](RenderSettings-haloStrength.md) | Size of the Light halos. |
| [reflectionBounces](RenderSettings-reflectionBounces.md) | The number of times a reflection includes other reflections. |
| [reflectionIntensity](RenderSettings-reflectionIntensity.md) | How much the skybox / custom cubemap reflection affects the Scene. |
| [skybox](RenderSettings-skybox.md) | The global skybox to use. |
| [subtractiveShadowColor](RenderSettings-subtractiveShadowColor.md) | The color used for the sun shadows in the Subtractive lightmode. |
| [sun](RenderSettings-sun.md) | The light used by the procedural skybox. |

### Inherited Members

### Properties

| Property | Description |
| --- | --- |
| [hideFlags](Object-hideFlags.md) | Controls whether the object is hidden, saved with the scene, and editable by the user. |
| [name](Object-name.md) | The name of the object. |

### Public Methods

| Method | Description |
| --- | --- |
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
