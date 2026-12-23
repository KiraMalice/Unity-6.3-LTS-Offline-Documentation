---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.TextValueField_1.TextValueInput.ApplyInputDeviceDelta.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.TextValueField_1.TextValueInput.ApplyInputDeviceDelta.html"
source_sha256: 1afdda48de80192c67662b32b0d8953419fdc27f634bfa232380a613d8aa6884
---

# [TextValueField<T0>](UIElements.TextValueField_1.TextValueInput.md).ApplyInputDeviceDelta

## Declaration

```csharp
public void ApplyInputDeviceDelta(Vector3 delta,
UIElements.DeltaSpeed speed,
TValueType startValue);
```

### Parameters

| Parameter | Description |
| --- | --- |
| delta | Delta on the move. |
| speed | Speed of the move. |
| startValue | Starting value. |

### Description

Called when the user is dragging the label to update the value contained in the field.
