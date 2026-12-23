---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LightProbes.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LightProbes.html"
source_sha256: 300d937de53ac4ad1e5b222645159e04fe4b2adc3960559e39f6868102bc2408
---

# LightProbes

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

Stores light probe data for all currently loaded Scenes.

The data includes: probe positions, Spherical Harmonics (SH) coefficients and the tetrahedral tessellation.  
  
You can modify the probe positions and coefficients, and update the tetrahedral tessellation at runtime. You can also swap the entire `LightProbes` object for a different pre-baked one using [LightmapSettings.lightProbes](LightmapSettings-lightProbes.md).  
  
To retrieve the `LightProbes` objects for a specific scene, use [LightProbes.GetInstantiatedLightProbesForScene](LightProbes.GetInstantiatedLightProbesForScene.md) or [LightProbes.GetSharedLightProbesForScene](LightProbes.GetSharedLightProbesForScene.md).  
  
Additional resources: [Light Probes in the Unity Manual](../Manual/LightProbes.md), [LightmapSettings](LightmapSettings.md), [ReceiveGI](ReceiveGI.md).

### Properties

| Property | Description |
| --- | --- |
| [bakedProbes](LightProbes-bakedProbes.md) | Coefficients of baked light probes. |
| [cellCount](LightProbes-cellCount.md) | The number of cells space is divided into (Read Only). |
| [cellCountSelf](LightProbes-cellCountSelf.md) | The number of cells space is divided into for this LightProbes object (Read Only). |
| [count](LightProbes-count.md) | The number of light probes (Read Only). |
| [countSelf](LightProbes-countSelf.md) | The number of light probes stored in this LightProbes object (Read Only). |
| [positions](LightProbes-positions.md) | Positions of the baked light probes (Read Only). |

### Public Methods

| Method | Description |
| --- | --- |
| [GetPositionsSelf](LightProbes.GetPositionsSelf.md) | Gets the positions of the baked light probes stored in this LightProbes object. |
| [SetPositionsSelf](LightProbes.SetPositionsSelf.md) | Sets the positions of the baked light probes stored in this LightProbes object. |

### Static Methods

| Method | Description |
| --- | --- |
| [CalculateInterpolatedLightAndOcclusionProbes](LightProbes.CalculateInterpolatedLightAndOcclusionProbes.md) | Calculate light probes and occlusion probes at the given world space positions. |
| [GetInstantiatedLightProbesForScene](LightProbes.GetInstantiatedLightProbesForScene.md) | Gets an instantiated clone of the LightProbes object for a specific scene. |
| [GetInterpolatedProbe](LightProbes.GetInterpolatedProbe.md) | Returns an interpolated probe for the given position for both real-time and baked light probes combined. |
| [GetSharedLightProbesForScene](LightProbes.GetSharedLightProbesForScene.md) | Gets the shared LightProbes object for a specific scene. |
| [Tetrahedralize](LightProbes.Tetrahedralize.md) | Synchronously tetrahedralize the currently loaded LightProbe positions. |
| [TetrahedralizeAsync](LightProbes.TetrahedralizeAsync.md) | Asynchronously tetrahedralize all currently loaded LightProbe positions. |

### Events

| Event | Description |
| --- | --- |
| [lightProbesUpdated](LightProbes-lightProbesUpdated.md) | Unity raises this event to indicate that the light probe structure (tetrahedralization) or values (spherical harmonics coefficients) have changed. |
| [needsRetetrahedralization](LightProbes-needsRetetrahedralization.md) | An event which is called when the number of currently loaded light probes changes due to additive scene loading or unloading. |
| [tetrahedralizationCompleted](LightProbes-tetrahedralizationCompleted.md) | Event which is called after LightProbes.Tetrahedralize or LightProbes.TetrahedralizeAsync has finished computing a tetrahedralization. |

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
