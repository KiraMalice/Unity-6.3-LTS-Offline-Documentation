---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/XR.HapticCapabilities-bufferOptimalSize.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/XR.HapticCapabilities-bufferOptimalSize.html"
source_sha256: a647f038856c41a75e34ff0a4217891d77a7be915c27503d2594af85261d4733
---

# [HapticCapabilities](XR.HapticCapabilities.md).bufferOptimalSize

## Declaration

```csharp
public uint bufferOptimalSize;
```

### Description

The optimal buffer size an [InputDevice](XR.InputDevice.md) expects to be sent via [InputDevice.SendHapticBuffer](XR.InputDevice.SendHapticBuffer.md) in order to provide a continuous rumble between individual frames.

Check that the device supports haptic buffers via [InputDevice.TryGetHapticCapabilities](XR.InputDevice.TryGetHapticCapabilities.md) and [HapticCapabilities.supportsBuffer](XR.HapticCapabilities-supportsBuffer.md).
Will be set to 0 if [HapticCapabilities.supportsBuffer](XR.HapticCapabilities-supportsBuffer.md) is false.
