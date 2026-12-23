---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Camera.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Camera.html"
source_sha256: 01cdc8008774ca05f58140fb458a52ececb7e1c6b71c9f40f4ee226a54c9551f
---

# Camera

class in
UnityEngine

/

Inherits from:[Behaviour](Behaviour.md)

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

[Switch to Manual](../Manual/class-Camera.md "Go to Camera Component in the Manual")

## Declaration

```csharp

```

### Description

A Camera is a device through which the player views the world.

A screen space point is defined in pixels. The bottom-left of the screen is (0,0); the right-top
is ([pixelWidth](Camera-pixelWidth.md),[pixelHeight](Camera-pixelHeight.md)). The z position is in world units from the Camera.  
  
A viewport space point is normalized and relative to the Camera. The bottom-left of the Camera is
(0,0); the top-right is (1,1). The z position is in world units from the Camera.  
  
A world space point is defined in global coordinates (for example, [Transform.position](Transform-position.md)).  
  
Additional resources: [camera component](../Manual/class-Camera.md).

### Static Properties

| Property | Description |
| --- | --- |
| [allCameras](Camera-allCameras.md) | Returns all enabled cameras in the Scene. |
| [allCamerasCount](Camera-allCamerasCount.md) | The number of cameras in the current Scene. |
| [current](Camera-current.md) | The camera we are currently rendering with, for low-level render control only (Read Only). |
| [kMaxAperture](Camera-kMaxAperture.md) | The maximum allowed aperture. |
| [kMaxBladeCount](Camera-kMaxBladeCount.md) | The maximum blade count for the aperture diaphragm. |
| [kMinAperture](Camera-kMinAperture.md) | The minimum allowed aperture. |
| [kMinBladeCount](Camera-kMinBladeCount.md) | The minimum blade count for the aperture diaphragm. |
| [main](Camera-main.md) | The first enabled Camera component that is tagged "MainCamera" (Read Only). |
| [onPostRender](Camera-onPostRender.md) | Delegate that you can use to execute custom code after a Camera renders the scene. |
| [onPreCull](Camera-onPreCull.md) | Delegate that you can use to execute custom code before a Camera culls the scene. |
| [onPreRender](Camera-onPreRender.md) | Delegate that you can use to execute custom code before a Camera renders the scene. |

### Properties

| Property | Description |
| --- | --- |
| [activeTexture](Camera-activeTexture.md) | Gets the temporary RenderTexture target for this Camera. |
| [actualRenderingPath](Camera-actualRenderingPath.md) | The rendering path that is currently being used (Read Only). |
| [allowDynamicResolution](Camera-allowDynamicResolution.md) | Dynamic Resolution Scaling. |
| [allowHDR](Camera-allowHDR.md) | High dynamic range rendering. |
| [allowMSAA](Camera-allowMSAA.md) | MSAA rendering. |
| [anamorphism](Camera-anamorphism.md) | The camera anamorphism. To use this property, enable UsePhysicalProperties. |
| [aperture](Camera-aperture.md) | The camera aperture. To use this property, enable UsePhysicalProperties. |
| [areVRStereoViewMatricesWithinSingleCullTolerance](Camera-areVRStereoViewMatricesWithinSingleCullTolerance.md) | Determines whether the stereo view matrices are suitable to allow for a single pass cull. |
| [aspect](Camera-aspect.md) | The aspect ratio (width divided by height). |
| [backgroundColor](Camera-backgroundColor.md) | The color with which the screen will be cleared. |
| [barrelClipping](Camera-barrelClipping.md) | The camera barrel clipping. To use this property, enable UsePhysicalProperties. |
| [bladeCount](Camera-bladeCount.md) | The blade count in the lens of the camera. To use this property, enable UsePhysicalProperties. |
| [cameraToWorldMatrix](Camera-cameraToWorldMatrix.md) | Matrix that transforms from camera space to world space (Read Only). |
| [cameraType](Camera-cameraType.md) | Identifies what kind of camera this is, using the CameraType enum. |
| [clearFlags](Camera-clearFlags.md) | How the camera clears the background. |
| [clearStencilAfterLightingPass](Camera-clearStencilAfterLightingPass.md) | Should the camera clear the stencil buffer after the deferred light pass? |
| [commandBufferCount](Camera-commandBufferCount.md) | Number of command buffers set up on this camera (Read Only). |
| [cullingMask](Camera-cullingMask.md) | This is used to render parts of the Scene selectively. |
| [cullingMatrix](Camera-cullingMatrix.md) | Sets a custom matrix for the camera to use for all culling queries. |
| [curvature](Camera-curvature.md) | The curvature of the blades. To use this property, enable UsePhysicalProperties. |
| [depth](Camera-depth.md) | Camera's depth in the camera rendering order. |
| [depthTextureMode](Camera-depthTextureMode.md) | How and if camera generates a depth texture. |
| [eventMask](Camera-eventMask.md) | Mask to select which layers can trigger events on the camera. |
| [farClipPlane](Camera-farClipPlane.md) | The distance of the far clipping plane from the Camera, in world units. |
| [fieldOfView](Camera-fieldOfView.md) | The vertical field of view of the Camera, in degrees. |
| [focalLength](Camera-focalLength.md) | The camera focal length, expressed in millimeters. To use this property, enable UsePhysicalProperties. |
| [focusDistance](Camera-focusDistance.md) | The focus distance of the lens. To use this property, enable UsePhysicalProperties. |
| [forceIntoRenderTexture](Camera-forceIntoRenderTexture.md) | Should camera rendering be forced into a RenderTexture. |
| [gateFit](Camera-gateFit.md) | There are two gates for a camera, the sensor gate and the resolution gate. The physical camera sensor gate is defined by the sensorSize property, the resolution gate is defined by the render target area. |
| [iso](Camera-iso.md) | The sensor sensitivity of the camera. To use this property, enable UsePhysicalProperties. |
| [isProcessingRenderRequest](Camera-isProcessingRenderRequest.md) | Whether the camera is currently processing a render request. |
| [layerCullDistances](Camera-layerCullDistances.md) | Per-layer culling distances. |
| [layerCullSpherical](Camera-layerCullSpherical.md) | How to perform per-layer culling for a Camera. |
| [lensShift](Camera-lensShift.md) | The lens offset of the camera. The lens shift is relative to the sensor size. For example, a lens shift of 0.5 offsets the sensor by half its horizontal size. |
| [nearClipPlane](Camera-nearClipPlane.md) | The distance of the near clipping plane from the Camera, in world units. |
| [nonJitteredProjectionMatrix](Camera-nonJitteredProjectionMatrix.md) | Get or set the raw projection matrix with no camera offset (no jittering). |
| [opaqueSortMode](Camera-opaqueSortMode.md) | Opaque object sorting mode. |
| [orthographic](Camera-orthographic.md) | Is the camera orthographic (true) or perspective (false)? |
| [orthographicSize](Camera-orthographicSize.md) | Camera's half-size when in orthographic mode. |
| [overrideSceneCullingMask](Camera-overrideSceneCullingMask.md) | Sets the culling mask used to determine which objects from which Scenes to draw. See EditorSceneManager.SetSceneCullingMask. |
| [pixelHeight](Camera-pixelHeight.md) | How tall is the camera in pixels (not accounting for dynamic resolution scaling) (Read Only). |
| [pixelRect](Camera-pixelRect.md) | Where on the screen is the camera rendered in pixel coordinates. |
| [pixelWidth](Camera-pixelWidth.md) | How wide is the camera in pixels (not accounting for dynamic resolution scaling) (Read Only). |
| [previousViewProjectionMatrix](Camera-previousViewProjectionMatrix.md) | Get the view projection matrix used on the last frame. |
| [projectionMatrix](Camera-projectionMatrix.md) | The 4x4 matrix that's used to transform world space coordinates to clip space coordinates. |
| [rect](Camera-rect.md) | Where on the screen is the camera rendered in normalized coordinates. |
| [renderCloudsInSceneView](Camera-renderCloudsInSceneView.md) | Whether Unity renders clouds in the Scene view for this camera. |
| [renderingPath](Camera-renderingPath.md) | The rendering path that should be used, if possible. |
| [scaledPixelHeight](Camera-scaledPixelHeight.md) | How tall is the camera in pixels (accounting for dynamic resolution scaling) (Read Only). |
| [scaledPixelWidth](Camera-scaledPixelWidth.md) | How wide is the camera in pixels (accounting for dynamic resolution scaling) (Read Only). |
| [scene](Camera-scene.md) | If not null, the camera will only render the contents of the specified Scene. |
| [sensorSize](Camera-sensorSize.md) | The size of the camera sensor, expressed in millimeters. |
| [shutterSpeed](Camera-shutterSpeed.md) | The exposure time of the camera, in seconts. To use this property, enable UsePhysicalProperties. |
| [stereoActiveEye](Camera-stereoActiveEye.md) | Returns the eye that is currently rendering. If called when stereo is not enabled it will return Camera.MonoOrStereoscopicEye.Mono. If called during a camera rendering callback such as OnRenderImage it will return the currently rendering eye. If called outside of a rendering callback and stereo is enabled, it will return the default eye which is Camera.MonoOrStereoscopicEye.Left. |
| [stereoConvergence](Camera-stereoConvergence.md) | Distance to a point where virtual eyes converge. |
| [stereoEnabled](Camera-stereoEnabled.md) | Stereoscopic rendering. |
| [stereoSeparation](Camera-stereoSeparation.md) | The distance between the virtual eyes. Use this to query or set the current eye separation. Note that most VR devices provide this value, in which case setting the value will have no effect. |
| [stereoTargetEye](Camera-stereoTargetEye.md) | Defines which eye of a VR display the Camera renders into. |
| [targetDisplay](Camera-targetDisplay.md) | Set the target display for this Camera. |
| [targetTexture](Camera-targetTexture.md) | Destination render texture. |
| [transparencySortAxis](Camera-transparencySortAxis.md) | An axis that describes the direction along which the distances of objects are measured for the purpose of sorting. |
| [transparencySortMode](Camera-transparencySortMode.md) | Transparent object sorting mode. |
| [useJitteredProjectionMatrixForTransparentRendering](Camera-useJitteredProjectionMatrixForTransparentRendering.md) | Should the jittered matrix be used for transparency rendering? |
| [useOcclusionCulling](Camera-useOcclusionCulling.md) | Whether or not the Camera will use occlusion culling during rendering. |
| [usePhysicalProperties](Camera-usePhysicalProperties.md) | Enable usePhysicalProperties to use physical camera properties to compute the field of view and the frustum. |
| [velocity](Camera-velocity.md) | Get the world-space speed of the camera (Read Only). |
| [worldToCameraMatrix](Camera-worldToCameraMatrix.md) | Matrix that transforms from world to camera space. |

### Public Methods

| Method | Description |
| --- | --- |
| [AddCommandBuffer](Camera.AddCommandBuffer.md) | Add a command buffer to be executed at a specified place. |
| [AddCommandBufferAsync](Camera.AddCommandBufferAsync.md) | Adds a command buffer to the GPU's async compute queues and executes that command buffer when graphics processing reaches a given point. |
| [CalculateFrustumCorners](Camera.CalculateFrustumCorners.md) | Given viewport coordinates, calculates the view space vectors pointing to the four frustum corners at the specified camera depth. |
| [CalculateObliqueMatrix](Camera.CalculateObliqueMatrix.md) | Calculates and returns oblique near-plane projection matrix. |
| [CopyFrom](Camera.CopyFrom.md) | Makes this camera's settings match other camera. |
| [CopyStereoDeviceProjectionMatrixToNonJittered](Camera.CopyStereoDeviceProjectionMatrixToNonJittered.md) | Sets the non-jittered projection matrix, sourced from the VR SDK. |
| [GetCommandBuffers](Camera.GetCommandBuffers.md) | Get command buffers to be executed at a specified place. This API is only available with the Built-in renderer. |
| [GetGateFittedFieldOfView](Camera.GetGateFittedFieldOfView.md) | Retrieves the effective vertical field of view of the camera, including GateFit. Fitting the sensor gate and the resolution gate has an impact on the final field of view. If the sensor gate aspect ratio is the same as the resolution gate aspect ratio or if the camera is not in physical mode, then this method returns the same value as the fieldofview property. |
| [GetGateFittedLensShift](Camera.GetGateFittedLensShift.md) | Retrieves the effective lens offset of the camera, including GateFit. Fitting the sensor gate and the resolution gate has an impact on the final obliqueness of the projection. If the sensor gate aspect ratio is the same as the resolution gate aspect ratio, then this method returns the same value as the lenshift property. If the camera is not in physical mode, then this methods returns Vector2.zero. |
| [GetStereoNonJitteredProjectionMatrix](Camera.GetStereoNonJitteredProjectionMatrix.md) | Gets the non-jittered projection matrix of a specific left or right stereoscopic eye. |
| [GetStereoProjectionMatrix](Camera.GetStereoProjectionMatrix.md) | Gets the projection matrix of a specific left or right stereoscopic eye. |
| [GetStereoViewMatrix](Camera.GetStereoViewMatrix.md) | Gets the left or right view matrix of a specific stereoscopic eye. |
| [RemoveAllCommandBuffers](Camera.RemoveAllCommandBuffers.md) | Remove all command buffers set on this camera. |
| [RemoveCommandBuffer](Camera.RemoveCommandBuffer.md) | Remove command buffer from execution at a specified place. |
| [RemoveCommandBuffers](Camera.RemoveCommandBuffers.md) | Remove command buffers from execution at a specified place. |
| [Render](Camera.Render.md) | Render the camera manually. |
| [RenderToCubemap](Camera.RenderToCubemap.md) | Render into a static cubemap from this camera. |
| [RenderWithShader](Camera.RenderWithShader.md) | Render the camera with shader replacement. |
| [Reset](Camera.Reset.md) | Revert all camera parameters to default. |
| [ResetAspect](Camera.ResetAspect.md) | Revert the aspect ratio to the screen's aspect ratio. |
| [ResetCullingMatrix](Camera.ResetCullingMatrix.md) | Make culling queries reflect the camera's built in parameters. |
| [ResetProjectionMatrix](Camera.ResetProjectionMatrix.md) | Make the projection reflect normal camera's parameters. |
| [ResetReplacementShader](Camera.ResetReplacementShader.md) | Remove shader replacement from camera. |
| [ResetStereoProjectionMatrices](Camera.ResetStereoProjectionMatrices.md) | Reset the camera to using the Unity computed projection matrices for all stereoscopic eyes. |
| [ResetStereoViewMatrices](Camera.ResetStereoViewMatrices.md) | Reset the camera to using the Unity computed view matrices for all stereoscopic eyes. |
| [ResetTransparencySortSettings](Camera.ResetTransparencySortSettings.md) | Resets this Camera's transparency sort settings to the default. Default transparency settings are taken from GraphicsSettings instead of directly from this Camera. |
| [ResetWorldToCameraMatrix](Camera.ResetWorldToCameraMatrix.md) | Make the rendering position reflect the camera's position in the Scene. |
| [ScreenPointToRay](Camera.ScreenPointToRay.md) | Returns a ray going from camera through a screen point. |
| [ScreenToViewportPoint](Camera.ScreenToViewportPoint.md) | Transforms position from screen space into viewport space. |
| [ScreenToWorldPoint](Camera.ScreenToWorldPoint.md) | Transforms a point from screen space into world space, where world space is defined as the coordinate system at the very top of your game's hierarchy. |
| [SetReplacementShader](Camera.SetReplacementShader.md) | Make the camera render with shader replacement. |
| [SetStereoProjectionMatrix](Camera.SetStereoProjectionMatrix.md) | Sets a custom projection matrix for a specific stereoscopic eye. |
| [SetStereoViewMatrix](Camera.SetStereoViewMatrix.md) | Sets a custom view matrix for a specific stereoscopic eye. |
| [SetTargetBuffers](Camera.SetTargetBuffers.md) | Sets the Camera to render to the chosen buffers of one or more RenderTextures. |
| [SubmitRenderRequest](Camera.SubmitRenderRequest.md) | Submits a render request to the camera outside of Unity render loop. |
| [TryGetCullingParameters](Camera.TryGetCullingParameters.md) | Get culling parameters for a camera. |
| [ViewportPointToRay](Camera.ViewportPointToRay.md) | Returns a ray going from camera through a viewport point. |
| [ViewportToScreenPoint](Camera.ViewportToScreenPoint.md) | Transforms position from viewport space into screen space. |
| [ViewportToWorldPoint](Camera.ViewportToWorldPoint.md) | Transforms position from viewport space into world space. |
| [WorldToScreenPoint](Camera.WorldToScreenPoint.md) | Transforms position from world space into screen space. |
| [WorldToViewportPoint](Camera.WorldToViewportPoint.md) | Transforms position from world space into viewport space. |

### Static Methods

| Method | Description |
| --- | --- |
| [CalculateProjectionMatrixFromPhysicalProperties](Camera.CalculateProjectionMatrixFromPhysicalProperties.md) | Calculates the projection matrix from focal length, sensor size, lens shift, near plane distance, far plane distance, and Gate fit parameters. To calculate the projection matrix without taking Gate fit into account, use Camera.GateFitMode.None . Additional resources: GateFitParameters |
| [FieldOfViewToFocalLength](Camera.FieldOfViewToFocalLength.md) | Converts field of view to focal length. Use either sensor height and vertical field of view or sensor width and horizontal field of view. |
| [FocalLengthToFieldOfView](Camera.FocalLengthToFieldOfView.md) | Converts focal length to field of view. |
| [GetAllCameras](Camera.GetAllCameras.md) | Fills an array of Camera with the current cameras in the Scene, without allocating a new array. |
| [HorizontalToVerticalFieldOfView](Camera.HorizontalToVerticalFieldOfView.md) | Converts the horizontal field of view (FOV) to the vertical FOV, based on the value of the aspect ratio parameter. |
| [VerticalToHorizontalFieldOfView](Camera.VerticalToHorizontalFieldOfView.md) | Converts the vertical field of view (FOV) to the horizontal FOV, based on the value of the aspect ratio parameter. |

### Messages

| Message | Description |
| --- | --- |
| [OnPostRender](Camera.OnPostRender.md) | Event function that Unity calls after a Camera renders the scene. |
| [OnPreCull](Camera.OnPreCull.md) | Event function that Unity calls before a Camera culls the scene. |
| [OnPreRender](Camera.OnPreRender.md) | Event function that Unity calls before a Camera renders the scene. |
| [OnRenderImage](Camera.OnRenderImage.md) | Event function that Unity calls after a Camera has finished rendering, that allows you to modify the Camera's final image. |
| [OnRenderObject](Camera.OnRenderObject.md) | OnRenderObject is called after camera has rendered the Scene. |
| [OnWillRenderObject](Camera.OnWillRenderObject.md) | OnWillRenderObject is called for each camera if the object is visible. |

### Delegates

| Delegate | Description |
| --- | --- |
| [CameraCallback](Camera.CameraCallback.md) | Delegate type for camera callbacks. |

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
