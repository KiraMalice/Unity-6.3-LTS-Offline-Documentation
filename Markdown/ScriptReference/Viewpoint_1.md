---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Viewpoint_1.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Viewpoint_1.html"
source_sha256: d47c77d796c12178eed32ded75635cc3524c8575aa97e3e6402978bc1ea794d0
---

# Viewpoint<T0>

class in
UnityEditor

## Declaration

```csharp

```

### Description

Defines a Viewpoint that can be selected from the Cameras overlay.

Use this base class with [ICameraLensData](ICameraLensData.md) to define a Viewpoint and expose a component in the Cameras overlay. If you expose a component in the Cameras overlay, you can use the Cameras overlay to look through that component in the Scene view.   
  
To use this class, you must have a custom representation of your camera lens in a [MonoBehaviour](MonoBehaviour.md).  
  
When detected, the Cameras overlay creates an instance of the Viewpoint class for each component that is type T0 in the scene.  
  
The Cameras overlay uses the icon that is attached to the component in the UI.

```csharp
using UnityEngine;

public class MyVirtualCamera : MonoBehaviour
{
    public float fov;
    public float nearPlane;
    public float farPlane;

    public bool physicalProps;
    public float focalLength;
    public Vector2 sensor;
    public Vector2 lensShift;
    public Camera.GateFitMode gateFit;
}
```

```csharp
using UnityEngine;
using UnityEditor;

class VirtualCameraViewpoint : Viewpoint<MyVirtualCamera>, ICameraLensData
{
    public VirtualCameraViewpoint(MyVirtualCamera target) : base(target) { }

    public float NearClipPlane => Target.nearPlane;

    public float FarClipPlane => Target.farPlane;

    // If you are not using physical properties, FieldOfView can change from the SceneView with the scrollwheel action while looking through a camera.
    public float FieldOfView { get => Target.fov; set => Target.fov = value; }

    public bool UsePhysicalProperties => Target.physicalProps;

    // If you are using physical properties, FocalLength can change from the SceneView with the scrollwheel action while looking through a camera.
    public float FocalLength { get => Target.focalLength; set => Target.focalLength = value; }

    public Vector2 SensorSize => Target.sensor;

    public Vector2 LensShift => Target.lensShift;

    public Camera.GateFitMode GateFit => Target.gateFit;

    // The SceneView sets orthographic to true when: 
    // - the 2DMode button is toggled on.
    // - orthographic view is set from the Orientation gizmo.
    //
    // In this example, our representation doesn't consider orthographic view.
    public bool Orthographic { get => false; set { } }
    public float OrthographicSize { get => 0; set { } }
}
```

### Properties

| Property | Description |
| --- | --- |
| [Position](Viewpoint_1.Position.md) | The world position. |
| [Rotation](Viewpoint_1.Rotation.md) | The world rotation. |
| [Target](Viewpoint_1.Target.md) | Returns the component the Viewpoint is attached to cast as T. |
| [TargetObject](Viewpoint_1.TargetObject.md) | A reference to the Component of type T this Viewpoint is attached to. |

### Constructors

| Constructor | Description |
| --- | --- |
| [Viewpoint\_1](Viewpoint_1-ctor.md) | Constructor. |

### Public Methods

| Method | Description |
| --- | --- |
| [CreateVisualElement](Viewpoint_1.CreateVisualElement.md) | CreateVisualElement is called when a Viewpoint is selected in the Cameras Overlay. |
