---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/android-input.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/android-input.html"
source_sha256: 50589908622652d6abad5bb10c103f552e10db43e3ae25680d2b7acac5b630fd
---

# Input for Android devices

Mobile devices are the primary target for Android applications. Unity provides an [Input System package](https://docs.unity3d.com/Packages/com.unity.inputsystem@latest) to handle user input on Android devices. This input solution is enabled by default for new projects.

**Note**: Unity also supports the legacy [Input Manager](class-InputManager.md) for existing projects. You can choose between the two input solutions through **Android Player settings** > **Other Settings** > **Configuration** > [**Active Input Handling**](class-PlayerSettingsAndroid.md#AndroidApplicationConfiguration).

The Input System package supports a variety of input devices on the Android platform, including mouse, keyboard, pen, touchscreen, sensors, joystick, and gamepads. For more information, refer to [Supported input devices](https://docs.unity3d.com/Packages/com.unity.inputsystem@latest?subfolder=/manual/supported-devices-reference.html) in the Input System package documentation.

For additional input features on Android, refer to the following sections:

## On-screen keyboard support

Android devices automatically display an on-screen touchscreen keyboard when users select editable UI elements, such as Input Fields created using [UGUI](https://docs.unity3d.com/Packages/com.unity.ugui@latest?subfolder=/manual/script-InputField.html), or TextField controls created using [UI Toolkit](UIE-uxml-element-TextField.md), or [IMGUI](gui-Controls.md). Unity automatically activates the Android keyboard and handles input from it. If you want to manually activate and configure the Android touchscreen keyboard behavior, refer to [Mobile Keyboard](MobileKeyboard.md).

## Gamepad support

Unity provides gamepad support allowing users to use physical controllers when playing your Android games. You can configure the level of gamepad support in the **Android Player settings** > **Other Settings** > **Configuration** > [**Android Gamepad Support Level**](class-PlayerSettingsAndroid.md#AndroidApplicationConfiguration). To handle gamepad input, use the [Input System package APIs](https://docs.unity3d.com/Packages/com.unity.inputsystem@latest?subfolder=/manual/query-gamepads.html).

## Additional resources

- [Introduction to Input](input-introduction.md)
- [`gamepadSupportLevel` API](../ScriptReference/PlayerSettings.Android.gamepadSupportLevel.md)
