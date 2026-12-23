---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/XR.Eyes.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/XR.Eyes.html"
source_sha256: ed3fbf47c21b73d8b3b866506fe1e24d197ba12475c2617c3ca441f31ba98fbc
---

# Eyes

struct in
UnityEngine.XR

/

Implemented in:[UnityEngine.XRModule](UnityEngine.XRModule.md)

## Declaration

```csharp

```

### Description

Contains eye tracking data from the device at an [XRNode](XR.XRNode.md) in the XR input subsystem.

Represents eye tracking data collected by the device. The Eyes type contains eye position, rotation, and data indicating the eye fixation point and blink values for both the left and right eye. All eye spatial information is in the Unity coordinate space.

### Public Methods

| Method | Description |
| --- | --- |
| [TryGetFixationPoint](XR.Eyes.TryGetFixationPoint.md) | Gets the point represents the convergence of the line of sight for both eyes. |
| [TryGetLeftEyeOpenAmount](XR.Eyes.TryGetLeftEyeOpenAmount.md) | Gets a value that represents the how far the left eye is open. |
| [TryGetLeftEyePosition](XR.Eyes.TryGetLeftEyePosition.md) | Gets the Vector3 that describes the position of the left eye. |
| [TryGetLeftEyeRotation](XR.Eyes.TryGetLeftEyeRotation.md) | Gets the Quaternion that describes the rotation of the left eye. |
| [TryGetRightEyeOpenAmount](XR.Eyes.TryGetRightEyeOpenAmount.md) | Gets a value that represents the how far the right eye is open. |
| [TryGetRightEyePosition](XR.Eyes.TryGetRightEyePosition.md) | Gets the Vector3 that describes the position of the right eye. |
| [TryGetRightEyeRotation](XR.Eyes.TryGetRightEyeRotation.md) | Gets the Quaternion that describes the rotation of the right eye. |
