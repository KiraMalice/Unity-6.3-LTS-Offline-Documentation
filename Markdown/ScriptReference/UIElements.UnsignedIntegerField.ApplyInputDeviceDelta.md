---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.UnsignedIntegerField.ApplyInputDeviceDelta.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.UnsignedIntegerField.ApplyInputDeviceDelta.html"
source_sha256: 7fec7e5c75d36e1935b9a0abd93b838033cb3f464fdc86e5866cbe4542eb7b2e
---

# [UnsignedIntegerField](UIElements.UnsignedIntegerField.md).ApplyInputDeviceDelta

## Declaration

```csharp
public void ApplyInputDeviceDelta(Vector3 delta,
UIElements.DeltaSpeed speed,
uint startValue);
```

### Parameters

| Parameter | Description |
| --- | --- |
| delta | A vector used to compute the value change. |
| speed | A multiplier for the value change. |
| startValue | The start value. |

### Description

Applies the values of a 3D delta and a speed from an input device.
