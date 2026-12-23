---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/tvos-remap-mfi-controller-buttons.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/tvos-remap-mfi-controller-buttons.html"
source_sha256: 12e994744a9b5e5edb80c76d11cf838095311b4cd53d39a0135813c03b228a44
---

# Remap buttons for a MFi controller

Made for iOS (MFi) controllers offer out of the box input mappings, but you can set up custom mappings using the [Unity Input System package](https://docs.unity3d.com/Packages/com.unity.inputsystem@latest).

## Set up custom button bindings

To remap buttons for a MFi device:

1. Create an **Input Action Asset** in your Unity project. For more information, refer to [Input action assets](https://docs.unity3d.com/Packages/com.unity.inputsystem@latest/index.html?subfolder=/manual/action-assets.html).
2. Double-click the **Input Action Asset** to open the **Actions Editor**.
3. In the **Actions Editor**, create an **Action** for each button you want to map. For more information, refer to [Input Actions Editor references](https://docs.unity3d.com/Packages/com.unity.inputsystem@latest/index.html?subfolder=/manual/actions-editor.html).
4. Create a **Binding** for each action.
5. Select a binding and use **Path** in the **Binding Properties** panel to assign a specific button for the MFi device.

To map buttons for supported controllers, use the following binding information:

| **Controller Type** | **Path to bind button** |
| --- | --- |
| All Gamepads | **Gamepad** > [Desired button] |
| iOS Gamepads | **Gamepad** > **iOS Gamepad** > [Desired button] |
| Specific iOS Gamepads. For example, a PlayStation DualSense controller. | **Gamepad** > **PlayStation Controller** > **iOS DualSense Gamepad** > [Desired button] |

After completing these steps, reference the Input Action Asset in your C# code. For more information, refer to [Create actions in code](https://docs.unity3d.com/Packages/com.unity.inputsystem@latest/index.html?subfolder=/manual/create-actions-in-code.html).

## Additional resources

- [Input devices on tvOS](tvos-supporting-input-devices.md)
- [Input System](https://docs.unity3d.com/Packages/com.unity.inputsystem@latest)
- [Input for iOS devices](ios-input.md)
