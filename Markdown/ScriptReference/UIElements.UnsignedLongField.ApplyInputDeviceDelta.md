---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.UnsignedLongField.ApplyInputDeviceDelta.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.UnsignedLongField.ApplyInputDeviceDelta.html"
source_sha256: a95f835b9bbdd5b28753b3d69fce444357a778099064c81c3335dc6091035b11
---

# [UnsignedLongField](UIElements.UnsignedLongField.md).ApplyInputDeviceDelta

## Declaration

```csharp
public void ApplyInputDeviceDelta(Vector3 delta,
UIElements.DeltaSpeed speed,
ulong startValue);
```

### Parameters

| Parameter | Description |
| --- | --- |
| delta | A vector used to compute the value change. |
| speed | A multiplier for the value change. |
| startValue | The start value. |

### Description

Applies the values of a 3D delta and a speed from an input device.
