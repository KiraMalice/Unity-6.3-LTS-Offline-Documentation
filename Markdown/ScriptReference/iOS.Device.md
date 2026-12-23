---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/iOS.Device.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/iOS.Device.html"
source_sha256: e7942c87f77e9d2a349646d736ea8ff9b0e92cb32c74ad90ad2a077aa212a159
---

# Device

class in
UnityEngine.iOS

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Interface into iOS specific functionality.

### Static Properties

| Property | Description |
| --- | --- |
| [advertisingIdentifier](iOS.Device-advertisingIdentifier.md) | The device advertising ID (IDFA) for ad attribution and analytics. |
| [advertisingTrackingEnabled](iOS.Device-advertisingTrackingEnabled.md) | Is advertising tracking enabled. |
| [deferSystemGesturesMode](iOS.Device-deferSystemGesturesMode.md) | Defer system gestures until the second swipe on specific edges. |
| [generation](iOS.Device-generation.md) | The generation of the device. (Read Only) |
| [hideHomeButton](iOS.Device-hideHomeButton.md) | Specifies whether the home button should be hidden in the iOS build of this application. |
| [iosAppOnMac](iOS.Device-iosAppOnMac.md) | Indicates whether the process is an iOS app running on a Mac. |
| [lowPowerModeEnabled](iOS.Device-lowPowerModeEnabled.md) | Indicates whether Low Power Mode is enabled on the device. |
| [runsOnSimulator](iOS.Device-runsOnSimulator.md) | Returns true if the process is an iOS app running on a Simulator. |
| [systemVersion](iOS.Device-systemVersion.md) | The version of the operating system currently running on the device. |
| [vendorIdentifier](iOS.Device-vendorIdentifier.md) | Vendor ID. |
| [wantsSoftwareDimming](iOS.Device-wantsSoftwareDimming.md) | Indicates whether the screen may be dimmed lower than the hardware is normally capable of by emulating it in software. |

### Static Methods

| Method | Description |
| --- | --- |
| [RequestStoreReview](iOS.Device.RequestStoreReview.md) | Request App Store rating and review from the user. |
| [ResetNoBackupFlag](iOS.Device.ResetNoBackupFlag.md) | Set file flag to be included in iCloud/iTunes backup. |
| [SetNoBackupFlag](iOS.Device.SetNoBackupFlag.md) | Set file flag to be excluded from iCloud/iTunes backup. This uses NSURLIsExcludedFromBackupKey. Note that you should set this property each time you save a file. |
