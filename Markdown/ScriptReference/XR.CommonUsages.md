---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/XR.CommonUsages.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/XR.CommonUsages.html"
source_sha256: 75089e54e7eb536f97f43bf77e09c14f74ddb3b1f9aa93b4fdbec6839384a795
---

# CommonUsages

class in
UnityEngine.XR

/

Implemented in:[UnityEngine.XRModule](UnityEngine.XRModule.md)

## Declaration

```csharp

```

### Description

Defines static variables that are used to retrieve input features from XR.InputDevice.TryGetFeatureValue.

Use these static variables to retrieve common feature values by usage for an XR.InputDevice.

### Static Properties

| Property | Description |
| --- | --- |
| [batteryLevel](XR.CommonUsages-batteryLevel.md) | Value representing the current battery life of this device. |
| [centerEyeAcceleration](XR.CommonUsages-centerEyeAcceleration.md) | The acceleration of the center eye on this device. |
| [centerEyeAngularAcceleration](XR.CommonUsages-centerEyeAngularAcceleration.md) | The angular acceleration of the center eye on this device, formatted as euler angles. |
| [centerEyeAngularVelocity](XR.CommonUsages-centerEyeAngularVelocity.md) | The angular velocity of the center eye on this device, formatted as euler angles. |
| [centerEyePosition](XR.CommonUsages-centerEyePosition.md) | The position of the center eye on this device. |
| [centerEyeRotation](XR.CommonUsages-centerEyeRotation.md) | The rotation of the center eye on this device. |
| [centerEyeVelocity](XR.CommonUsages-centerEyeVelocity.md) | The velocity of the center eye on this device. |
| [colorCameraAcceleration](XR.CommonUsages-colorCameraAcceleration.md) | The acceleration of the color camera on this device. |
| [colorCameraAngularAcceleration](XR.CommonUsages-colorCameraAngularAcceleration.md) | The angular acceleration of the color camera on this device, formatted as euler angles. |
| [colorCameraAngularVelocity](XR.CommonUsages-colorCameraAngularVelocity.md) | The angular velocity of the color camera on this device, formatted as euler angles. |
| [colorCameraPosition](XR.CommonUsages-colorCameraPosition.md) | The position of the color camera on this device. |
| [colorCameraRotation](XR.CommonUsages-colorCameraRotation.md) | The rotation of the color camera on this device. |
| [colorCameraVelocity](XR.CommonUsages-colorCameraVelocity.md) | The velocity of the color camera on this device. |
| [deviceAcceleration](XR.CommonUsages-deviceAcceleration.md) | The acceleration of the device. |
| [deviceAngularAcceleration](XR.CommonUsages-deviceAngularAcceleration.md) | The angular acceleration of this device, formatted as euler angles. |
| [deviceAngularVelocity](XR.CommonUsages-deviceAngularVelocity.md) | The angular velocity of this device, formatted as euler angles. |
| [devicePosition](XR.CommonUsages-devicePosition.md) | The position of the device. |
| [deviceRotation](XR.CommonUsages-deviceRotation.md) | The rotation of this device. |
| [deviceVelocity](XR.CommonUsages-deviceVelocity.md) | The velocity of the device. |
| [eyesData](XR.CommonUsages-eyesData.md) | An Eyes struct containing eye tracking data collected from the device. |
| [grip](XR.CommonUsages-grip.md) | Represents the users grip on the controller. |
| [gripButton](XR.CommonUsages-gripButton.md) | A binary measure of whether the device is being gripped. |
| [handData](XR.CommonUsages-handData.md) | Value representing the hand data for this device. |
| [isTracked](XR.CommonUsages-isTracked.md) | Informs to the developer whether the device is currently being tracked. |
| [leftEyeAcceleration](XR.CommonUsages-leftEyeAcceleration.md) | The acceleration of the left eye on this device. |
| [leftEyeAngularAcceleration](XR.CommonUsages-leftEyeAngularAcceleration.md) | The angular acceleration of the left eye on this device, formatted as euler angles. |
| [leftEyeAngularVelocity](XR.CommonUsages-leftEyeAngularVelocity.md) | The angular velocity of the left eye on this device, formatted as euler angles. |
| [leftEyePosition](XR.CommonUsages-leftEyePosition.md) | The position of the left eye on this device. |
| [leftEyeRotation](XR.CommonUsages-leftEyeRotation.md) | The rotation of the left eye on this device. |
| [leftEyeVelocity](XR.CommonUsages-leftEyeVelocity.md) | The velocity of the left eye on this device. |
| [menuButton](XR.CommonUsages-menuButton.md) | Represents a menu button, used to pause, go back, or otherwise exit gameplay. |
| [primary2DAxis](XR.CommonUsages-primary2DAxis.md) | The primary touchpad or joystick on a device. |
| [primary2DAxisClick](XR.CommonUsages-primary2DAxisClick.md) | Represents the primary 2D axis being clicked or otherwise depressed. |
| [primary2DAxisTouch](XR.CommonUsages-primary2DAxisTouch.md) | Represents the primary 2D axis being touched. |
| [primaryButton](XR.CommonUsages-primaryButton.md) | The primary face button being pressed on a device, or sole button if only one is available. |
| [primaryTouch](XR.CommonUsages-primaryTouch.md) | The primary face button being touched on a device. |
| [rightEyeAcceleration](XR.CommonUsages-rightEyeAcceleration.md) | The acceleration of the right eye on this device. |
| [rightEyeAngularAcceleration](XR.CommonUsages-rightEyeAngularAcceleration.md) | The angular acceleration of the right eye on this device, formatted as euler angles. |
| [rightEyeAngularVelocity](XR.CommonUsages-rightEyeAngularVelocity.md) | The angular velocity of the right eye on this device, formatted as euler angles. |
| [rightEyePosition](XR.CommonUsages-rightEyePosition.md) | The position of the right eye on this device. |
| [rightEyeRotation](XR.CommonUsages-rightEyeRotation.md) | The rotation of the right eye on this device. |
| [rightEyeVelocity](XR.CommonUsages-rightEyeVelocity.md) | The velocity of the right eye on this device. |
| [secondary2DAxis](XR.CommonUsages-secondary2DAxis.md) | A secondary touchpad or joystick on a device. |
| [secondary2DAxisClick](XR.CommonUsages-secondary2DAxisClick.md) | Represents the secondary 2D axis being clicked or otherwise depressed. |
| [secondary2DAxisTouch](XR.CommonUsages-secondary2DAxisTouch.md) | Represents the secondary 2D axis being touched. |
| [secondaryButton](XR.CommonUsages-secondaryButton.md) | The secondary face button being pressed on a device. |
| [secondaryTouch](XR.CommonUsages-secondaryTouch.md) | The secondary face button being touched on a device. |
| [trackingState](XR.CommonUsages-trackingState.md) | Represents the values being tracked for this device. |
| [trigger](XR.CommonUsages-trigger.md) | A trigger-like control, pressed with the index finger. |
| [triggerButton](XR.CommonUsages-triggerButton.md) | A binary measure of whether the index finger is activating the trigger. |
| [userPresence](XR.CommonUsages-userPresence.md) | Use this property to test whether the user is currently wearing or interacting with the XR device. The exact behavior of this property depends on the device type. While some devices have dedicated proximity sensors, you can generally assume a user is present with the device when this property returns true. |
