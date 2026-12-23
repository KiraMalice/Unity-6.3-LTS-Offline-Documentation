---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/iOS.Xcode.BackgroundModesOptions.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/iOS.Xcode.BackgroundModesOptions.html"
source_sha256: f8fad43026241b20277f56943c672782001550cf5cb63ca3751492a6146e2414
---

# BackgroundModesOptions

enumeration

## Declaration

```csharp

```

### Description

"This enumeration type describes the various actions an app can take while it is running in the background on iOS. The values are flags, meaning they can be combined with the | operator.

### Properties

| Property | Description |
| --- | --- |
| [None](iOS.Xcode.BackgroundModesOptions.None.md) | No background modes are necessary. |
| [AudioAirplayPiP](iOS.Xcode.BackgroundModesOptions.AudioAirplayPiP.md) | The app plays or records audio while in the background. |
| [LocationUpdates](iOS.Xcode.BackgroundModesOptions.LocationUpdates.md) | The app keeps the user informed of their location. |
| [VoiceOverIP](iOS.Xcode.BackgroundModesOptions.VoiceOverIP.md) | The app provides Voice over IP functionality. |
| [NewsstandDownloads](iOS.Xcode.BackgroundModesOptions.NewsstandDownloads.md) | The app downloads Newsstand content. |
| [ExternalAccessoryCommunication](iOS.Xcode.BackgroundModesOptions.ExternalAccessoryCommunication.md) | The app communicates with external hardware accessories. |
| [UsesBluetoothLEAccessory](iOS.Xcode.BackgroundModesOptions.UsesBluetoothLEAccessory.md) | The app works with Bluetooth accessories. |
| [ActsAsABluetoothLEAccessory](iOS.Xcode.BackgroundModesOptions.ActsAsABluetoothLEAccessory.md) | The app acts as a Bluetooth accessory. |
| [BackgroundFetch](iOS.Xcode.BackgroundModesOptions.BackgroundFetch.md) | The app downloads small amounts of data regularly. |
| [RemoteNotifications](iOS.Xcode.BackgroundModesOptions.RemoteNotifications.md) | The app needs to download content when a push notification arrives without delay. |
| [Processing](iOS.Xcode.BackgroundModesOptions.Processing.md) | The app executes scheduled tasks while in the background. |
| [NearbyInteraction](iOS.Xcode.BackgroundModesOptions.NearbyInteraction.md) | The app locates and interacts with nearby devices. |
| [NetworkAuthentication](iOS.Xcode.BackgroundModesOptions.NetworkAuthentication.md) | The app can authenticate and change networks in the background. |
| [PushToTalk](iOS.Xcode.BackgroundModesOptions.PushToTalk.md) | The app launches in response to a push notification and plays audible content in the background. |
