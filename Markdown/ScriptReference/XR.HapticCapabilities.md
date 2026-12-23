---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/XR.HapticCapabilities.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/XR.HapticCapabilities.html"
source_sha256: 64418a58d2f2d776ef8faf05fa602bc0b1fc07a02b7079099484f3ae44f59e04
---

# HapticCapabilities

struct in
UnityEngine.XR

/

Implemented in:[UnityEngine.XRModule](UnityEngine.XRModule.md)

## Declaration

```csharp

```

### Description

Describes the haptic capabilities of the device at an [XRNode](XR.XRNode.md) in the XR input subsystem.

### Properties

| Property | Description |
| --- | --- |
| [bufferFrequencyHz](XR.HapticCapabilities-bufferFrequencyHz.md) | The frequency (in Hz) that this device plays back buffered haptic data. |
| [bufferMaxSize](XR.HapticCapabilities-bufferMaxSize.md) | The maximum amount of data that can be sent to an InputDevice via InputDevice.SendHapticBuffer. |
| [bufferOptimalSize](XR.HapticCapabilities-bufferOptimalSize.md) | The optimal buffer size an InputDevice expects to be sent via InputDevice.SendHapticBuffer in order to provide a continuous rumble between individual frames. |
| [numChannels](XR.HapticCapabilities-numChannels.md) | The number of channels that this device plays back haptic data. |
| [supportsBuffer](XR.HapticCapabilities-supportsBuffer.md) | True if this device supports sending a haptic buffer. |
| [supportsImpulse](XR.HapticCapabilities-supportsImpulse.md) | True if this device supports sending a haptic impulse. |
