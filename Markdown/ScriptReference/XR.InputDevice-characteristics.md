---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/XR.InputDevice-characteristics.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/XR.InputDevice-characteristics.html"
source_sha256: f9a6194e0f795b7ca35974b585fb580fdfcbf945ae946b056894253b56da9247
---

# [InputDevice](XR.InputDevice.md).characteristics

## Declaration

```csharp
public XR.InputDeviceCharacteristics characteristics;
```

### Description

Read Only. A bitmask of enumerated flags describing the characteristics of this InputDevice.

Use **Characteristics** to determine whether an **InputDevice** has specific features or capabilities. For example, if the set of [InputDeviceCharacteristics](XR.InputDeviceCharacteristics.md) includes both [InputDeviceCharacteristics.HeldInHand](XR.InputDeviceCharacteristics.HeldInHand.md) and [InputDeviceCharacteristics.Left](XR.InputDeviceCharacteristics.Left.md), then the device provides tracking data for the left hand.  
  
**Characteristics** is a bitmask. Use the bitwise operators to test for specific flags. For example, to determine whether an **InputDevice** has a camera, use the conditional:  
  
`(inputDevice.characteristics & InputDeviceCharacteristics.Camera) == InputDeviceCharacteristics.Camera`.
