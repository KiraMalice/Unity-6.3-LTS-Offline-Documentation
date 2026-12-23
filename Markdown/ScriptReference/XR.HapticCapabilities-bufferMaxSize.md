---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/XR.HapticCapabilities-bufferMaxSize.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/XR.HapticCapabilities-bufferMaxSize.html"
source_sha256: be0780a825f1b272acb9e1bc54de17bd44b63be3eb31657219e43c54285369c0
---

# [HapticCapabilities](XR.HapticCapabilities.md).bufferMaxSize

## Declaration

```csharp
public uint bufferMaxSize;
```

### Description

The maximum amount of data that can be sent to an [InputDevice](XR.InputDevice.md) via [InputDevice.SendHapticBuffer](XR.InputDevice.SendHapticBuffer.md).

If the InputDevice receives an amount of data greater than this, then [InputDevice.SendHapticBuffer](XR.InputDevice.SendHapticBuffer.md) fails and a rumble is not triggered.
Check that the device supports haptic buffers via [InputDevice.TryGetHapticCapabilities](XR.InputDevice.TryGetHapticCapabilities.md) and [HapticCapabilities.supportsBuffer](XR.HapticCapabilities-supportsBuffer.md).
Will be set to 0 if [HapticCapabilities.supportsBuffer](XR.HapticCapabilities-supportsBuffer.md) is false.
