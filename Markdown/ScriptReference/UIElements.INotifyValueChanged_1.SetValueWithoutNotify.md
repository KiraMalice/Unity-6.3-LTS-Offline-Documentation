---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.INotifyValueChanged_1.SetValueWithoutNotify.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.INotifyValueChanged_1.SetValueWithoutNotify.html"
source_sha256: b4879b9e18df676273d47c4c92ef7b50998f87d135e399a5aa2c2e6b7768502a
---

# [INotifyValueChanged<T0>](UIElements.INotifyValueChanged_1.md).SetValueWithoutNotify

## Declaration

```csharp
public void SetValueWithoutNotify(T newValue);
```

### Parameters

| Parameter | Description |
| --- | --- |
| newValue | The new value to be set. |

### Description

Sets the value and, even if different, doesn't notify registers callbacks with a ChangeEvent\_1
