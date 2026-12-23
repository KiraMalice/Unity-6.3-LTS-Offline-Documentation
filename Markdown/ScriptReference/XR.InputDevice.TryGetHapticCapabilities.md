---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/XR.InputDevice.TryGetHapticCapabilities.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/XR.InputDevice.TryGetHapticCapabilities.html"
source_sha256: baa6f58ec37c60c029126354d456c4c2b25317a207ec7a83a6b950df1c08e745
---

# [InputDevice](XR.InputDevice.md).TryGetHapticCapabilities

## Declaration

```csharp
public bool TryGetHapticCapabilities(out XR.HapticCapabilities capabilities);
```

### Parameters

| Parameter | Description |
| --- | --- |
| capabilities | A HapticCapabilities struct to receive the capabilities of this device. |

### Returns

**bool**
Returns true if the device supports any form of haptics. Returns false otherwise.

### Description

Gets the haptic capabilities of the device.
