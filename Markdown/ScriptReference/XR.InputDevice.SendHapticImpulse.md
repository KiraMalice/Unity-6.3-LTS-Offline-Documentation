---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/XR.InputDevice.SendHapticImpulse.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/XR.InputDevice.SendHapticImpulse.html"
source_sha256: b7e46f26a4838162e189729cb655273c657ff720de6195fed5b670c03ecf835a
---

# [InputDevice](XR.InputDevice.md).SendHapticImpulse

## Declaration

```csharp
public bool SendHapticImpulse(uint channel,
float amplitude,
float duration);
```

### Parameters

| Parameter | Description |
| --- | --- |
| channel | The channel to receive the impulse. |
| amplitude | The normalized (0.0 to 1.0) amplitude value of the haptic impulse to play on the device. |
| duration | The duration in seconds that the haptic impulse will play. Only supported on Oculus. |

### Returns

**bool**
Returns true if successful. Returns false otherwise.

### Description

Sends a haptic impulse to a device.

Sends an impulse (amplitude and frequency) to a device.  
  
 **Note:** Not all devices support all parameters (OpenVR currently only supports amplitude). To determine whether impulse haptics are supported, call the TryGetHapticCapabilities method and inspect the supportsImpulse property.
