---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/XR.InputDevice.SendHapticBuffer.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/XR.InputDevice.SendHapticBuffer.html"
source_sha256: a60f9965089ab59fce295f918cb1e443eb602aa3aba227a5e162ac0127ced842
---

# [InputDevice](XR.InputDevice.md).SendHapticBuffer

## Declaration

```csharp
public bool SendHapticBuffer(uint channel,
byte[] buffer);
```

### Parameters

| Parameter | Description |
| --- | --- |
| channel | The channel to receive the data. |
| buffer | A raw byte buffer that contains the haptic data to send to the device. |

### Returns

**bool**
Returns true if successful. Returns false otherwise.

### Description

Sends a raw buffer of haptic data to the device.

The buffered data plays at the sampleRate rate, represented by the frequencyHz value returned by a call to the TryGetCapabilities method, until it completes.  
  
 **Note:** Not all devices support playing haptic buffers. To determine whether buffered haptics are supported, call the [InputDevice.TryGetHapticCapabilities](XR.InputDevice.TryGetHapticCapabilities.md) method and inspect the [HapticCapabilities.supportsBuffer](XR.HapticCapabilities-supportsBuffer.md) property. Also, the size of the buffer sent to the [InputDevice](XR.InputDevice.md) must never be greater than [HapticCapabilities.bufferMaxSize](XR.HapticCapabilities-bufferMaxSize.md).
