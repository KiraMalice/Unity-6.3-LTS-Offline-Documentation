---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.DoubleField.ApplyInputDeviceDelta.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.DoubleField.ApplyInputDeviceDelta.html"
source_sha256: 3365069d1d452093d75e521619add46c2adf9513a1c72514d151309c1ae5ed3c
---

# [DoubleField](UIElements.DoubleField.md).ApplyInputDeviceDelta

## Declaration

```csharp
public void ApplyInputDeviceDelta(Vector3 delta,
UIElements.DeltaSpeed speed,
double startValue);
```

### Parameters

| Parameter | Description |
| --- | --- |
| delta | A vector used to compute the value change. |
| speed | A multiplier for the value change. |
| startValue | The start value. |

### Description

Applies the values of a 3D delta and a speed from an input device.
