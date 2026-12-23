---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/HandleUtility.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/HandleUtility.html"
source_sha256: b3c76d57f06d9dcd75fb17845672b13c8cdb99bf885c9659f17610b39adcb834
---

# HandleUtility

class in
UnityEditor

## Declaration

```csharp

```

### Description

Helper functions for Scene View style 3D GUI.

These are mainly mathematical functions that assist in converting between the 3D Scene space and the 2D GUI. The functions are used in the construction of the Unity Editor itself and so using them is a good way to make your own [Handles](Handles.md) GUIs consistent with Unity's.

### Static Properties

| Property | Description |
| --- | --- |
| [acceleration](HandleUtility-acceleration.md) | Get standard acceleration for dragging values (Read Only). |
| [nearestControl](HandleUtility-nearestControl.md) | The controlID of the nearest Handle to the mouse cursor. |
| [niceMouseDelta](HandleUtility-niceMouseDelta.md) | Get nice mouse delta to use for dragging a float value (Read Only). |
| [niceMouseDeltaZoom](HandleUtility-niceMouseDeltaZoom.md) | Get nice mouse delta to use for zooming (Read Only). |

### Static Methods

| Method | Description |
| --- | --- |
| [AddControl](HandleUtility.AddControl.md) | Record a distance measurement from a handle. |
| [AddDefaultControl](HandleUtility.AddDefaultControl.md) | Add the ID for a default control. This will be picked if nothing else is. |
| [CalcLineTranslation](HandleUtility.CalcLineTranslation.md) | Map a mouse drag onto a movement along a line in 3D space. |
| [ClosestPointToArc](HandleUtility.ClosestPointToArc.md) | Get the point on an arc (in 3D space) which is closest to the current mouse position. |
| [ClosestPointToDisc](HandleUtility.ClosestPointToDisc.md) | Get the point on an disc (in 3D space) which is closest to the current mouse position. |
| [ClosestPointToPolyLine](HandleUtility.ClosestPointToPolyLine.md) | Get the point on a polyline (in 3D space) which is closest to the current mouse position. |
| [DecodeSelectionId](HandleUtility.DecodeSelectionId.md) | Translates a Vector4 selectionId value retrieved from GPU into a single integer picking index. |
| [DistancePointBezier](HandleUtility.DistancePointBezier.md) | Calculate distance between a point and a Bezier curve. |
| [DistancePointLine](HandleUtility.DistancePointLine.md) | Calculate distance between a point and a line. |
| [DistancePointToLine](HandleUtility.DistancePointToLine.md) | Distance from a point p in 2d to a line defined by two points a and b. |
| [DistancePointToLineSegment](HandleUtility.DistancePointToLineSegment.md) | Distance from a point p in 2d to a line segment defined by two points a and b. |
| [DistanceToArc](HandleUtility.DistanceToArc.md) | Returns the distance in pixels from the mouse pointer to a 3D section of a disc. |
| [DistanceToCircle](HandleUtility.DistanceToCircle.md) | Returns the distance in pixels from the mouse pointer to a camera facing circle. |
| [DistanceToCone](HandleUtility.DistanceToCone.md) | Returns the distance in pixels from the mouse pointer to a cone. |
| [DistanceToCube](HandleUtility.DistanceToCube.md) | Returns the distance in pixels from the mouse pointer to a cube. |
| [DistanceToDisc](HandleUtility.DistanceToDisc.md) | Returns the distance in pixels from the mouse pointer to a 3D disc. |
| [DistanceToLine](HandleUtility.DistanceToLine.md) | Returns the distance in pixels from the mouse pointer to a line. |
| [DistanceToPolyLine](HandleUtility.DistanceToPolyLine.md) | Returns the distance in pixels from the mouse pointer to a polyline. |
| [DistanceToRectangle](HandleUtility.DistanceToRectangle.md) | Returns the distance in pixels from the mouse pointer to a rectangle on screen. |
| [EncodeSelectionId](HandleUtility.EncodeSelectionId.md) | Translates a single integer picking index into a Vector4 selectionId value. The Vector4 selectionId is used to render the picking render textures during picking rendering. |
| [FindNearestVertex](HandleUtility.FindNearestVertex.md) | Returns the nearest vertex to a guiPoint within a maximum radius of 50 pixels. |
| [GetHandleSize](HandleUtility.GetHandleSize.md) | Get world space size of a manipulator handle at given position. |
| [GetOverlappingObjects](HandleUtility.GetOverlappingObjects.md) | Gets an ordered list of objects that would be picked under the give mouse position. |
| [GetPickingIncludeExcludeEntityIdList](HandleUtility.GetPickingIncludeExcludeEntityIdList.md) | Gets the picking PickingIncludeExcludeEntityIdList for the currently executing BatchRendererGroup.OnPerformCulling callback. |
| [GetSelectionOutlineIncludeExcludeEntityIdList](HandleUtility.GetSelectionOutlineIncludeExcludeEntityIdList.md) | Gets the selection outline PickingIncludeExcludeEntityIdList for the currently executing BatchRendererGroup.OnPerformCulling callback. |
| [GUIPointToScreenPixelCoordinate](HandleUtility.GUIPointToScreenPixelCoordinate.md) | Converts a 2D GUI position to screen pixel coordinates. |
| [GUIPointToWorldRay](HandleUtility.GUIPointToWorldRay.md) | Convert 2D GUI position to a world space ray. |
| [PickAllObjects](HandleUtility.PickAllObjects.md) | Creates a list of all GameObjects under the specified position in screen coordinates. |
| [PickGameObject](HandleUtility.PickGameObject.md) | Pick game object closest to specified position. |
| [PickRectObjects](HandleUtility.PickRectObjects.md) | Pick GameObjects that lie within a specified screen rectangle. |
| [PlaceObject](HandleUtility.PlaceObject.md) | Casts a ray against the loaded scenes and returns the nearest intersected point on a collider. |
| [PointOnLineParameter](HandleUtility.PointOnLineParameter.md) | Returns the parameter for the projection of the point on the given line. |
| [PopCamera](HandleUtility.PopCamera.md) | Retrieve all camera settings. |
| [ProjectPointLine](HandleUtility.ProjectPointLine.md) | Project point onto a line. |
| [PushCamera](HandleUtility.PushCamera.md) | Store all camera settings. |
| [RaySnap](HandleUtility.RaySnap.md) | Casts ray against the Scene and reports whether an object lies in its path. |
| [RegisterRenderPickingCallback](HandleUtility.RegisterRenderPickingCallback.md) | Registers a callback to invoke when Unity renders for picking. |
| [Repaint](HandleUtility.Repaint.md) | Repaint the current view. |
| [UnregisterRenderPickingCallback](HandleUtility.UnregisterRenderPickingCallback.md) | Unregisters the callback that was previously registered for custom picking rendering.The method throws InvalidOperationException if you try to call it inside render picking callbacks. |
| [WorldPointToSizedRect](HandleUtility.WorldPointToSizedRect.md) | Calculate a rectangle to display a 2D GUI element near a projected point in 3D space. |
| [WorldToGUIPoint](HandleUtility.WorldToGUIPoint.md) | Convert a world space point to a 2D GUI position. |
| [WorldToGUIPointWithDepth](HandleUtility.WorldToGUIPointWithDepth.md) | Convert a world space point to a 2D GUI position. |

### Events

| Event | Description |
| --- | --- |
| [getAuthoringObjectForEntity](HandleUtility-getAuthoringObjectForEntity.md) | The user-defined callback that Unity uses to retrieve the Unity Object associated with a DOTS Entity. |
| [getEntitiesForAuthoringObject](HandleUtility-getEntitiesForAuthoringObject.md) | The user-defined callback that Unity uses to retrieve the DOTS Entity IDs associated with a Unity Object. |
| [getEntityIdsForAuthoringObject](HandleUtility-getEntityIdsForAuthoringObject.md) | The user-defined callback that Unity uses to retrieve the DOTS Entity IDs associated with a Unity Object. |
| [pickGameObjectCustomPasses](HandleUtility-pickGameObjectCustomPasses.md) | Subscribe to this event to add additional picking objects to the HandleUtility.PickGameObject method. |
| [placeObjectCustomPasses](HandleUtility-placeObjectCustomPasses.md) | Subscribe to this event to handle object placement in the SceneView. |

### Delegates

| Delegate | Description |
| --- | --- |
| [PickGameObjectCallback](HandleUtility.PickGameObjectCallback.md) | This is the method definition for pickGameObjectCustomPasses. |
| [PlaceObjectDelegate](HandleUtility.PlaceObjectDelegate.md) | This is the method definition for placeObjectCustomPasses. |
| [RenderPickingCallback](HandleUtility.RenderPickingCallback.md) | The delegate type to use with RegisterRenderPickingCallback and UnregisterRenderPickingCallback. |
| [ResolvePickingCallback](HandleUtility.ResolvePickingCallback.md) | The delegate type to return from RenderPickingCallback through the RenderPickingResult.resolver member. |
| [ResolvePickingWithWorldPositionCallback](HandleUtility.ResolvePickingWithWorldPositionCallback.md) | The delegate type to return from RenderPickingCallback through the RenderPickingResult.resolverWithWorldPos member, with the additional world space position and depth information of where the click occurred. |
