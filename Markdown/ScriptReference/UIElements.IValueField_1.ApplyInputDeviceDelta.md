---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.IValueField_1.ApplyInputDeviceDelta.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.IValueField_1.ApplyInputDeviceDelta.html"
source_sha256: 4d076e5b013809afbcf70a9c1d18980841156765b112bdc5253ec7c891367af0
---

# [IValueField<T0>](UIElements.IValueField_1.md).ApplyInputDeviceDelta

## Declaration

```csharp
public void ApplyInputDeviceDelta(Vector3 delta,
UIElements.DeltaSpeed speed,
T startValue);
```

### Parameters

| Parameter | Description |
| --- | --- |
| delta | A vector used to compute the value change. |
| speed | A multiplier for the value change. |
| startValue | The start value. |

### Description

Applies the values of a 3D delta and a speed from an input device.
