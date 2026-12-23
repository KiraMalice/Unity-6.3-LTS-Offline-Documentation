---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/XR.XRDisplaySubsystem.ReprojectionMode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/XR.XRDisplaySubsystem.ReprojectionMode.html"
source_sha256: 0b283fb9dccc9af18474ea970114cc159fcd03b43515ff284f40ef3995b993d4
---

# ReprojectionMode

enumeration

## Declaration

```csharp

```

### Description

The kind of reprojection the app requests to stabilize its holographic rendering relative to the user's head motion.

### Properties

| Property | Description |
| --- | --- |
| [Unspecified](XR.XRDisplaySubsystem.ReprojectionMode.Unspecified.md) | Does not specify the type of reprojection mode to use. |
| [PositionAndOrientation](XR.XRDisplaySubsystem.ReprojectionMode.PositionAndOrientation.md) | Stabilizes the image for changes to both the user's head position and orientation. This is best for world-locked content that you want to remain stationary as the user walks around. |
| [OrientationOnly](XR.XRDisplaySubsystem.ReprojectionMode.OrientationOnly.md) | Stabilizes the image only for changes to the user's head orientation, ignores changes in position. This is best for body-locked content that you want to move with the user as they walk around, such as a 360-degree video. |
| [None](XR.XRDisplaySubsystem.ReprojectionMode.None.md) | Does not stabilize the image for the user's head motion and instead fixes it in the display. Note that this is only comfortable for users when you use it sparingly, for example when the only visible content is a small cursor. |
