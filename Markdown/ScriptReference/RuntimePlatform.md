---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/RuntimePlatform.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/RuntimePlatform.html"
source_sha256: 91085c2fb8da4c8f4c0c7fe2aeac19d5bdda053e2578ec0315f79858b924968b
---

# RuntimePlatform

enumeration

## Declaration

```csharp

```

### Description

The platform application is running. Returned by Application.platform.

**Note:** The difference between using RuntimePlatform and Platform dependent compilation
is that using RuntimePlatform is evaluated at runtime while Platform dependent compilation is
evaluated at compile time. So if you can use platform dependent compilation, don't hesitate to use it. In most cases, you can
get the same functionality using both, and using the defines will produce smaller and faster code, as you don't need to check at runtime.
There are some cases where RuntimePlatform is needed at runtime.

### Properties

| Property | Description |
| --- | --- |
| [OSXEditor](RuntimePlatform.OSXEditor.md) | In the Unity editor on macOS. |
| [OSXPlayer](RuntimePlatform.OSXPlayer.md) | In the player on macOS. |
| [WindowsPlayer](RuntimePlatform.WindowsPlayer.md) | In the player on Windows. |
| [WindowsEditor](RuntimePlatform.WindowsEditor.md) | In the Unity editor on Windows. |
| [IPhonePlayer](RuntimePlatform.IPhonePlayer.md) | In the player on iPhone or iPad devices. |
| [Android](RuntimePlatform.Android.md) | In the player on Android devices. |
| [LinuxPlayer](RuntimePlatform.LinuxPlayer.md) | In the player on Linux. |
| [LinuxEditor](RuntimePlatform.LinuxEditor.md) | In the Unity editor on Linux. |
| [WebGLPlayer](RuntimePlatform.WebGLPlayer.md) | In the player on WebGL |
| [WSAPlayerX86](RuntimePlatform.WSAPlayerX86.md) | In the player on Windows Store Apps when CPU architecture is X86. |
| [WSAPlayerX64](RuntimePlatform.WSAPlayerX64.md) | In the player on Windows Store Apps when CPU architecture is X64. |
| [WSAPlayerARM](RuntimePlatform.WSAPlayerARM.md) | In the player on Windows Store Apps when CPU architecture is ARM. |
| [PS4](RuntimePlatform.PS4.md) | In the player on the Playstation 4. |
| [XboxOne](RuntimePlatform.XboxOne.md) | In the player on Xbox One. |
| [tvOS](RuntimePlatform.tvOS.md) | In the player on the Apple's tvOS. |
| [Switch](RuntimePlatform.Switch.md) | In the player on Nintendo Switch. |
| [GameCoreXboxSeries](RuntimePlatform.GameCoreXboxSeries.md) | In the player on GameCoreXboxSeries. |
| [GameCoreXboxOne](RuntimePlatform.GameCoreXboxOne.md) | In the player on GameCoreXboxOne. |
| [PS5](RuntimePlatform.PS5.md) | In the player on the Playstation 5. |
| [EmbeddedLinuxArm64](RuntimePlatform.EmbeddedLinuxArm64.md) | In the player on EmbeddedLinuxArm64. |
| [EmbeddedLinuxX64](RuntimePlatform.EmbeddedLinuxX64.md) | In the player on EmbeddedLinuxX64. |
| [LinuxServer](RuntimePlatform.LinuxServer.md) | In the server on Linux. |
| [WindowsServer](RuntimePlatform.WindowsServer.md) | In the server on Windows. |
| [OSXServer](RuntimePlatform.OSXServer.md) | In the server on macOS. |
| [QNXArm64](RuntimePlatform.QNXArm64.md) | In the player on QNXArm64. |
| [QNXX64](RuntimePlatform.QNXX64.md) | In the player on QNXX64. |
| [VisionOS](RuntimePlatform.VisionOS.md) | In the player on visionOS. |
| [Switch2](RuntimePlatform.Switch2.md) | In the player on Nintendo Switch 2. |
