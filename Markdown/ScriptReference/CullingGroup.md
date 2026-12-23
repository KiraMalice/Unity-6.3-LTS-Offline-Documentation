---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/CullingGroup.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/CullingGroup.html"
source_sha256: 0359fbf7183895ad8c2685890218f7734ad2da9f5b82268706ffba5f8e8a899c
---

# CullingGroup

class in
UnityEngine

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Describes a set of bounding spheres that should have their visibility and distances maintained.

### Properties

| Property | Description |
| --- | --- |
| [enabled](CullingGroup-enabled.md) | Pauses culling group execution. |
| [onStateChanged](CullingGroup-onStateChanged.md) | Sets the callback that will be called when a sphere's visibility and/or distance state has changed. |
| [targetCamera](CullingGroup-targetCamera.md) | Locks the CullingGroup to a specific camera. |

### Constructors

| Constructor | Description |
| --- | --- |
| [CullingGroup](CullingGroup-ctor.md) | Create a CullingGroup. |

### Public Methods

| Method | Description |
| --- | --- |
| [Dispose](CullingGroup.Dispose.md) | Clean up all memory used by the CullingGroup immediately. |
| [EraseSwapBack](CullingGroup.EraseSwapBack.md) | Erase a given bounding sphere by moving the final sphere on top of it. |
| [GetDistance](CullingGroup.GetDistance.md) | Get the current distance band index of a given sphere. |
| [IsVisible](CullingGroup.IsVisible.md) | Returns true if the bounding sphere at index is currently visible from any of the contributing cameras. |
| [QueryIndices](CullingGroup.QueryIndices.md) | Retrieve the indices of spheres that have particular visibility and/or distance states. |
| [SetBoundingDistances](CullingGroup.SetBoundingDistances.md) | Set bounding distances for 'distance bands' the group should compute, as well as options for how spheres falling into each distance band should be treated. |
| [SetBoundingSphereCount](CullingGroup.SetBoundingSphereCount.md) | Sets the number of bounding spheres in the bounding spheres array that are actually being used. |
| [SetBoundingSpheres](CullingGroup.SetBoundingSpheres.md) | Sets the array of bounding sphere definitions that the CullingGroup should compute culling for. |
| [SetDistanceReferencePoint](CullingGroup.SetDistanceReferencePoint.md) | Set the reference point from which distance bands are measured. |

### Delegates

| Delegate | Description |
| --- | --- |
| [StateChanged](CullingGroup.StateChanged.md) | This delegate is used for recieving a callback when a sphere's distance or visibility state has changed. |
