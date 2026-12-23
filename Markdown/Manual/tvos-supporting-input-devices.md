---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/tvos-supporting-input-devices.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/tvos-supporting-input-devices.html"
source_sha256: a0983cdb2dd65c4a3ab25c976833092f5e313d23ce7a97f28b83f01788e50b67
---

# Input devices on tvOS

tvOS supports two primary input devices: the Apple TV Remote and Made for iOS (MFi) controllers. This page provides an overview of the input devices and how to support them in your Unity application.

**Note**: Unity handles these input devices through the [Input System package](https://docs.unity3d.com/Packages/com.unity.inputsystem@latest), which is enabled by default for new projects. Unity also supports the legacy [Input Manager](class-InputManager.md) for existing projects. You can choose between the two input solutions through **tvOS Player settings** > **Other Settings** > **Configuration** > [**Active Input Handling**](tvos-player-settings.md#Configuration).

## Apple TV Remote

The Apple TV Remote is a multi-purpose input device that works as a traditional menu navigation controller, app controller, and as a touch gesture device. Unity routes Apple TV Remote input to corresponding Unity APIs performing no further processing on the input. Your application might need some adjustments to its input scheme to leverage the Apple TV Remote’s specific input features. For example, your application can treat it as a traditional application controller with one analog axis and an extra action button. For specific Apple guidelines on using the Apple TV Remote, refer to [Remotes](https://developer.apple.com/design/human-interface-guidelines/remotes).

### Apple TV Remote feature reference

Use the following reference table to understand and access specific TV Remote features when using the [Input System](https://docs.unity3d.com/Packages/com.unity.inputsystem@latest) package.

| **Feature** | **Description** |
| --- | --- |
| **Touch area** | To access touch information on the Apple TV Remote (first generation) use [`UnityEngine.InputSystem.EnhancedTouch.Touch`](https://docs.unity3d.com/Packages/com.unity.inputsystem@latest/index.html?subfolder=/api/UnityEngine.InputSystem.EnhancedTouch.Touch.html). |
| **Touch area press** | A press of the touch area on the Apple TV Remote (first generation) maps to [Gamepad button A](https://docs.unity3d.com/Packages/com.unity.inputsystem@latest/index.html?subfolder=/api/UnityEngine.InputSystem.Gamepad.html#UnityEngine_InputSystem_Gamepad_aButton). |
| **Swipe to the edge of the remote** | A swipe on the Apple TV Remote (first generation) generates [directional pad (D-pad)](https://docs.unity3d.com/Packages/com.unity.inputsystem@latest/index.html?subfolder=/api/UnityEngine.InputSystem.Gamepad.html#UnityEngine_InputSystem_Gamepad_dpad) up/down/left/right button presses. |
| **Clickpad** | The Clickpad on the Apple TV Remote (second generation) generates [directional pad (D-pad)](https://docs.unity3d.com/Packages/com.unity.inputsystem@latest/index.html?subfolder=/api/UnityEngine.InputSystem.Gamepad.html#UnityEngine_InputSystem_Gamepad_dpad) button presses. Pressing the centre of the clickpad generates a [Gamepad button A](https://docs.unity3d.com/Packages/com.unity.inputsystem@latest/index.html?subfolder=/api/UnityEngine.InputSystem.Gamepad.html#UnityEngine_InputSystem_Gamepad_aButton) press. |
| **Play/Pause button** | A press of the Play/Pause button generates a [button X](https://docs.unity3d.com/Packages/com.unity.inputsystem@latest/index.html?subfolder=/api/UnityEngine.InputSystem.Gamepad.html#UnityEngine_InputSystem_Gamepad_xButton) press. |
| **Menu button long press** | A long press calls the tvOS task switcher. You can’t override this behavior. |
| **Menu button short press** | You can process short taps of the menu buttons using [UnityEngine.tvOS.Remote.allowExitToHome](../ScriptReference/tvOS.Remote-allowExitToHome.md). When [allowExitToHome](../ScriptReference/tvOS.Remote-allowExitToHome.md) is true, pressing the Menu button on the remote causes the application to exit and return to the system home screen. This allows users to quickly navigate away from the application. When [allowExitToHome](../ScriptReference/tvOS.Remote-allowExitToHome.md) is set to false, the application handles the Menu button press. In this case, define custom behavior for the button such as opening an in-app menu or performing another action. |
| **Gyroscope** | Gyroscope functionality isn’t supported when developing for tvOS with Unity. |
| **Accelerometer** | Accelerometer functionality isn’t supported when developing for tvOS with Unity. |

### Apple TV Remote Scripting API

You can control the Apple TV Remote operational modes via a dedicated API. For more information, refer to [Remote](../ScriptReference/tvOS.Remote.md).

## Made for iOS controllers

Unity supports Made for iOS (MFi) controllers when developing for iOS and tvOS. MFi devices are a set of controllers and devices that are certified to work across Apple devices. MFi controllers offer out of the box input mappings, or you can set up custom mappings using the [Unity Input System package](https://docs.unity3d.com/Packages/com.unity.inputsystem@latest). For more information, refer to [Remap buttons for a MFi controller](tvos-remap-mfi-controller-buttons.md).

**Note**: When developing for tvOS, up to two additional wireless MFi controllers can be connected to an Apple TV device. Your application can use the controllers in the same way as iOS MFi controllers, but you must ensure its usability with the Apple TV Remote alone.

## Additional resources

- [Introduction to Input](input-introduction.md)
- [Remap buttons for a MFi controller](tvos-remap-mfi-controller-buttons.md)
- [Input System](https://docs.unity3d.com/Packages/com.unity.inputsystem@latest)
- [Remote](../ScriptReference/tvOS.Remote.md)
- [Input for iOS devices](ios-input.md)
