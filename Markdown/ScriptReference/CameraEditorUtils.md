---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/CameraEditorUtils.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/CameraEditorUtils.html"
source_sha256: d35129d2a6ada9323f899c19be1fff9a457d02149c7f687e90b0e7e41219fa27
---

# CameraEditorUtils

class in
UnityEditor

## Declaration

```csharp

```

### Description

Utilities for cameras.

### Static Properties

| Property | Description |
| --- | --- |
| [GameViewAspectRatio](CameraEditorUtils.GameViewAspectRatio.md) | The aspect ratio of the game view. |
| [virtualCameraPreviewInstantiator](CameraEditorUtils-virtualCameraPreviewInstantiator.md) | Override this function to pass your own Camera provider to generate previews for virtual cameras. |

### Static Methods

| Method | Description |
| --- | --- |
| [DrawFrustumGizmo](CameraEditorUtils.DrawFrustumGizmo.md) | Draw the frustrum gizmo of a camera. |
| [GetFrustumAspectRatio](CameraEditorUtils.GetFrustumAspectRatio.md) | Calculate the frustrum aspect ratio of a camera. |
| [GetFrustumPlaneAt](CameraEditorUtils.GetFrustumPlaneAt.md) | Calculate the points of the frustrum plane facing the viewer at a specific distance.The points array will be filled with the calculated points in the following order: left bottom, left top, right top and right bottom. |
| [HandleFrustum](CameraEditorUtils.HandleFrustum.md) | Draw the frustrum handles for a camera. |
| [IsViewportRectValidToRender](CameraEditorUtils.IsViewportRectValidToRender.md) | Check whether a viewport is valid. |
| [PerspectiveClipToWorld](CameraEditorUtils.PerspectiveClipToWorld.md) | Calculate the world space position of a point in clip space.The z component will be used to get the point at the distance z from the viewer. |
| [TryGetFrustum](CameraEditorUtils.TryGetFrustum.md) | Calculate the frustrum corners.Corners are calculated in this order: left bottom, left top, right top, right bottom. |
| [TryGetSensorGateFrustum](CameraEditorUtils.TryGetSensorGateFrustum.md) | Calculate the frustrum corners from the sensor physical properties, without taking gate fitting into account. To get the actual frustum with gate fit adjustment, use CameraEditorUtils.TryGetFrustum. This method is equivalent to CameraEditorUtils.TryGetFrustum for non-physical cameras.Corners are calculated in this order: left bottom, left top, right top, right bottom. |
