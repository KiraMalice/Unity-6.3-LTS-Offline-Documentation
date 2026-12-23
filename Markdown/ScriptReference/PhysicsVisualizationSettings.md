---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PhysicsVisualizationSettings.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PhysicsVisualizationSettings.html"
source_sha256: fe67c073b5d25b9f30ce00faa4658c83f35d055ef9ab91bdcbb5e4609f42dfb0
---

# PhysicsVisualizationSettings

class in
UnityEditor

## Declaration

```csharp

```

### Description

This class contains the settings controlling the Physics Debug Visualization.

Additional resources: [PhysicsDebugWindow](PhysicsDebugWindow.md).

### Static Properties

| Property | Description |
| --- | --- |
| [articulationBodyColor](PhysicsVisualizationSettings-articulationBodyColor.md) | Color for Articulation Bodies. |
| [baseAlpha](PhysicsVisualizationSettings-baseAlpha.md) | Alpha amount used for transparency blending. |
| [centerOfMassUseScreenSize](PhysicsVisualizationSettings-centerOfMassUseScreenSize.md) | Whether or not the center of mass visualization should be constant screen space size. |
| [colorVariance](PhysicsVisualizationSettings-colorVariance.md) | Used to disinguish neighboring Colliders. |
| [contactColor](PhysicsVisualizationSettings-contactColor.md) | Contact arrow color. |
| [contactImpulseColor](PhysicsVisualizationSettings-contactImpulseColor.md) | ContactPoint.impulse arrow color. |
| [contactSeparationColor](PhysicsVisualizationSettings-contactSeparationColor.md) | Contact point separation color. |
| [devOptions](PhysicsVisualizationSettings-devOptions.md) | Shows extra options used to develop and debug the physics visualization. |
| [dirtyCount](PhysicsVisualizationSettings-dirtyCount.md) | Dirty marker used for refreshing the GUI. |
| [enableMouseSelect](PhysicsVisualizationSettings-enableMouseSelect.md) | Enables the mouse-over highlighting and mouse selection modes. |
| [forceOverdraw](PhysicsVisualizationSettings-forceOverdraw.md) | Forcing the drawing of Colliders on top of any other geometry, regardless of depth. |
| [inertiaTensorScale](PhysicsVisualizationSettings-inertiaTensorScale.md) | The scale by which the inertia tensor lines are multiplied. |
| [kinematicColor](PhysicsVisualizationSettings-kinematicColor.md) | Color for kinematic Rigidbodies. |
| [maxNumberOfQueries](PhysicsVisualizationSettings-maxNumberOfQueries.md) | The maximum number of queries that the PhysicsDebugWindow will visualize at one given time. |
| [queryColor](PhysicsVisualizationSettings-queryColor.md) | Color that the Physics Debugger uses for query visualization. |
| [rigidbodyColor](PhysicsVisualizationSettings-rigidbodyColor.md) | Color for Rigidbodies, primarily active ones. |
| [showAllContacts](PhysicsVisualizationSettings-showAllContacts.md) | Whether the PhysicsDebugWindow visualizes all contacts. |
| [showCollisionGeometry](PhysicsVisualizationSettings-showCollisionGeometry.md) | Should the PhysicsDebugWindow display the collision geometry. |
| [showContactImpulse](PhysicsVisualizationSettings-showContactImpulse.md) | Whether the PhysicsDebugWindow shows ContactPoint.impulse. |
| [showContacts](PhysicsVisualizationSettings-showContacts.md) | Whether the PhysicsDebugWindow shows contacts. |
| [showContactSeparation](PhysicsVisualizationSettings-showContactSeparation.md) | Whether the PhysicsDebugWindow shows contact separation. |
| [sleepingBodyColor](PhysicsVisualizationSettings-sleepingBodyColor.md) | Color for Rigidbodies that are controlled by the physics simulator, but are not currently being simulated. |
| [staticColor](PhysicsVisualizationSettings-staticColor.md) | Color for Colliders that do not have a Rigidbody component. |
| [terrainTilesMax](PhysicsVisualizationSettings-terrainTilesMax.md) | Maximum number of mesh tiles available to draw all Terrain Colliders. |
| [triggerColor](PhysicsVisualizationSettings-triggerColor.md) | Color for Colliders that are Triggers. |
| [useContactFiltering](PhysicsVisualizationSettings-useContactFiltering.md) | Whether PhysicsDebugWindow takes the PhysicsVisualizationSettings filtering settings into account when visualizing contacts. |
| [useSceneCam](PhysicsVisualizationSettings-useSceneCam.md) | Controls whether the SceneView or the GameView camera is used. |
| [useVariedContactColors](PhysicsVisualizationSettings-useVariedContactColors.md) | Whether varied colors are used for PhysicsDebugWindow contact visualization. |
| [viewDistance](PhysicsVisualizationSettings-viewDistance.md) | Colliders within this distance will be displayed. |

### Static Methods

| Method | Description |
| --- | --- |
| [ClearMouseHighlight](PhysicsVisualizationSettings.ClearMouseHighlight.md) | Clears the highlighted Collider. |
| [DeinitDebugDraw](PhysicsVisualizationSettings.DeinitDebugDraw.md) | Deinitializes the physics debug visualization system and tracking of changes Colliders. |
| [GetQueryFilterState](PhysicsVisualizationSettings.GetQueryFilterState.md) | Gets the query filtering state of PhysicsVisualizationSettings |
| [GetShowArticulationBodies](PhysicsVisualizationSettings.GetShowArticulationBodies.md) | Should Articulation Bodies be shown by the Physics Visualizer. |
| [GetShowBoxColliders](PhysicsVisualizationSettings.GetShowBoxColliders.md) | Should BoxColliders be shown. |
| [GetShowCapsuleColliders](PhysicsVisualizationSettings.GetShowCapsuleColliders.md) | Should CapsuleColliders be shown. |
| [GetShowCollisionLayer](PhysicsVisualizationSettings.GetShowCollisionLayer.md) | Should the given layer be considered by the display filter. |
| [GetShowCollisionLayerMask](PhysicsVisualizationSettings.GetShowCollisionLayerMask.md) | Should the mask representing the layers be considered by the display filter. |
| [GetShowKinematicBodies](PhysicsVisualizationSettings.GetShowKinematicBodies.md) | Should the kinematic Rigidbodies be considered by the display filter. |
| [GetShowMeshColliders](PhysicsVisualizationSettings.GetShowMeshColliders.md) | Should MeshColliders be shown. |
| [GetShowPhysicsSceneMask](PhysicsVisualizationSettings.GetShowPhysicsSceneMask.md) | Return a mask representing scenes that are enabled by display filter |
| [GetShowRigidbodies](PhysicsVisualizationSettings.GetShowRigidbodies.md) | Should any Rigidbodies be considered by the display filter. |
| [GetShowSleepingBodies](PhysicsVisualizationSettings.GetShowSleepingBodies.md) | Should the sleeping Rigidbodies be considered by the display filter. |
| [GetShowSphereColliders](PhysicsVisualizationSettings.GetShowSphereColliders.md) | Should SphereColliders be shown. |
| [GetShowStaticColliders](PhysicsVisualizationSettings.GetShowStaticColliders.md) | Should the Colliders without a Rigidbody component be considered by the display filter. |
| [GetShowTerrainColliders](PhysicsVisualizationSettings.GetShowTerrainColliders.md) | Should TerrainColliders be shown. |
| [GetShowTriggers](PhysicsVisualizationSettings.GetShowTriggers.md) | Should the triggers be considered by the display filter. |
| [GetShowUnitySceneMask](PhysicsVisualizationSettings.GetShowUnitySceneMask.md) | Returns a mask that represents Unity scenes that are enabled by the display filter. |
| [HasMouseHighlight](PhysicsVisualizationSettings.HasMouseHighlight.md) | Returns true if there currently is any kind of physics object highlighted. |
| [InitDebugDraw](PhysicsVisualizationSettings.InitDebugDraw.md) | Initializes the physics debug visualization system. The system must be initialized for any physics objects to be visualized. It is normally initialized by the PhysicsDebugWindow. |
| [Reset](PhysicsVisualizationSettings.Reset.md) | Resets the visualization options to their default state. |
| [SetQueryFilterState](PhysicsVisualizationSettings.SetQueryFilterState.md) | Sets the query filtering state of PhysicsVisualizationSettings |
| [SetShowArticulationBodies](PhysicsVisualizationSettings.SetShowArticulationBodies.md) | Should Articulation Bodies be shown by the Physics Visualizer. |
| [SetShowBoxColliders](PhysicsVisualizationSettings.SetShowBoxColliders.md) | Should BoxColliders be shown. |
| [SetShowCapsuleColliders](PhysicsVisualizationSettings.SetShowCapsuleColliders.md) | Should CapsuleColliders be shown. |
| [SetShowCollisionLayer](PhysicsVisualizationSettings.SetShowCollisionLayer.md) | Should the given layer be considered by the display filter. |
| [SetShowCollisionLayerMask](PhysicsVisualizationSettings.SetShowCollisionLayerMask.md) | Should the mask representing the layers be considered by the display filter. |
| [SetShowForAllFilters](PhysicsVisualizationSettings.SetShowForAllFilters.md) | Enables or disables all filtering items. |
| [SetShowKinematicBodies](PhysicsVisualizationSettings.SetShowKinematicBodies.md) | Should the kinematic Rigidbodies be considered by the display filter. |
| [SetShowMeshColliders](PhysicsVisualizationSettings.SetShowMeshColliders.md) | Should MeshColliders be shown. |
| [SetShowPhysicsSceneMask](PhysicsVisualizationSettings.SetShowPhysicsSceneMask.md) | Should the scene mask be considered by the display filter. |
| [SetShowRigidbodies](PhysicsVisualizationSettings.SetShowRigidbodies.md) | Should any Rigidbodies be considered by the display filter. |
| [SetShowSleepingBodies](PhysicsVisualizationSettings.SetShowSleepingBodies.md) | Should sleeping Rigidbodies and Articulation Bodies be considered by the display filter. |
| [SetShowSphereColliders](PhysicsVisualizationSettings.SetShowSphereColliders.md) | Should SphereColliders be shown. |
| [SetShowStaticColliders](PhysicsVisualizationSettings.SetShowStaticColliders.md) | Should the Colliders without a Rigidbody component be considered by the display filter. |
| [SetShowTerrainColliders](PhysicsVisualizationSettings.SetShowTerrainColliders.md) | Should TerrainColliders be shown. |
| [SetShowTriggers](PhysicsVisualizationSettings.SetShowTriggers.md) | Should the triggers be considered by the display filter. |
| [SetShowUnitySceneMask](PhysicsVisualizationSettings.SetShowUnitySceneMask.md) | Sets the Unity scene mask that should be considered by the filter. |
| [UpdateMouseHighlight](PhysicsVisualizationSettings.UpdateMouseHighlight.md) | Updates the mouse-over highlight at the given mouse position in screen space. |
