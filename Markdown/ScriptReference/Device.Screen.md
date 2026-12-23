---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Device.Screen.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Device.Screen.html"
source_sha256: b1f326ab59cc90be598552d2e5306296e7e1155e1e7b01e598d5d963157c792e
---

# Screen

class in
UnityEngine.Device

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Access platform-specific display information.

This class has the same functionality as [Screen](Screen.md) and also mimics platform-specific behavior in the Unity Editor. Use it together with the Device Simulator to test platform-specific behaviors inside the Editor. Outside of the Editor, this class behaves exactly like the [Screen](Screen.md) class. Unity strips all simulation capabilities during the build process. Use the original [Screen](Screen.md) class if you work directly with the Unity Editor (for example, to create a custom Editor tool) and you don't need to use any simulated values.

### Static Properties

| Property | Description |
| --- | --- |
| [autorotateToLandscapeLeft](Device.Screen-autorotateToLandscapeLeft.md) | This has the same functionality as Screen.autorotateToLandscapeLeft and also mimics platform-specific behavior in the Unity Editor. |
| [autorotateToLandscapeRight](Device.Screen-autorotateToLandscapeRight.md) | This has the same functionality as Screen.autorotateToLandscapeRight and also mimics platform-specific behavior in the Unity Editor. |
| [autorotateToPortrait](Device.Screen-autorotateToPortrait.md) | This has the same functionality as Screen.autorotateToPortrait and also mimics platform-specific behavior in the Unity Editor. |
| [autorotateToPortraitUpsideDown](Device.Screen-autorotateToPortraitUpsideDown.md) | This has the same functionality as Screen.autorotateToPortraitUpsideDown and also mimics platform-specific behavior in the Unity Editor. |
| [brightness](Device.Screen-brightness.md) | This has the same functionality as Screen.brightness. At the moment, the Device Simulator doesn't support simulation of this property. |
| [currentResolution](Device.Screen-currentResolution.md) | This has the same functionality as Screen.currentResolution and also mimics platform-specific behavior in the Unity Editor. |
| [cutouts](Device.Screen-cutouts.md) | This has the same functionality as Screen.cutouts and also mimics platform-specific behavior in the Unity Editor. |
| [dpi](Device.Screen-dpi.md) | This has the same functionality as Screen.dpi and also mimics platform-specific behavior in the Unity Editor. |
| [fullScreen](Device.Screen-fullScreen.md) | This has the same functionality as Screen.fullScreen and also mimics platform-specific behavior in the Unity Editor. |
| [fullScreenMode](Device.Screen-fullScreenMode.md) | This has the same functionality as Screen.fullScreenMode and also mimics platform-specific behavior in the Unity Editor. |
| [height](Device.Screen-height.md) | This has the same functionality as Screen.height and also mimics platform-specific behavior in the Unity Editor. |
| [mainWindowDisplayInfo](Device.Screen-mainWindowDisplayInfo.md) | The Device Simulator doesn't simulate this property. |
| [mainWindowPosition](Device.Screen-mainWindowPosition.md) | The Device Simulator doesn't simulate this property. |
| [msaaSamples](Device.Screen-msaaSamples.md) | This has the same functionality as Screen.msaaSamples and also mimics platform-specific behavior in the Unity Editor. |
| [orientation](Device.Screen-orientation.md) | This has the same functionality as Screen.orientation and also mimics platform-specific behavior in the Unity Editor. |
| [resolutions](Device.Screen-resolutions.md) | This has the same functionality as Screen.resolutions and also mimics platform-specific behavior in the Unity Editor. |
| [safeArea](Device.Screen-safeArea.md) | This has the same functionality as Screen.safeArea and also mimics platform-specific behavior in the Unity Editor. |
| [sleepTimeout](Device.Screen-sleepTimeout.md) | This has the same functionality as Screen.sleepTimeout. At the moment, the Device Simulator doesn't support simulation of this property. |
| [width](Device.Screen-width.md) | This has the same functionality as Screen.width and also mimics platform-specific behavior in the Unity Editor. |

### Static Methods

| Method | Description |
| --- | --- |
| [GetDisplayLayout](Device.Screen.GetDisplayLayout.md) | The Device Simulator doesn't simulate this property. Additional resources: DisplayInfo, Screen.GetDisplayLayout |
| [MoveMainWindowTo](Device.Screen.MoveMainWindowTo.md) | The Device Simulator doesn't simulate this method. |
| [SetMSAASamples](Device.Screen.SetMSAASamples.md) | This has the same functionality as Screen.SetMSAASamples and also mimics platform-specific behavior in the Unity Editor. |
| [SetResolution](Device.Screen.SetResolution.md) | This has the same functionality as Screen.SetResolution and also mimics platform-specific behavior in the Unity Editor. |
