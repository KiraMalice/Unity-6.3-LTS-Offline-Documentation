---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.TextValueField_1.ApplyInputDeviceDelta.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.TextValueField_1.ApplyInputDeviceDelta.html"
source_sha256: 9c638c3b689aae0683cb1cd9db691b1b240a05da7bef32d175833fe5b752e6f5
---

# [TextValueField<T0>](UIElements.TextValueField_1.md).ApplyInputDeviceDelta

## Declaration

```csharp
public void ApplyInputDeviceDelta(Vector3 delta,
UIElements.DeltaSpeed speed,
TValueType startValue);
```

### Parameters

| Parameter | Description |
| --- | --- |
| delta | A vector used to compute the value change. |
| speed | A multiplier for the value change. |
| startValue | The start value. |

### Description

Applies the values of a 3D delta and a speed from an input device.
