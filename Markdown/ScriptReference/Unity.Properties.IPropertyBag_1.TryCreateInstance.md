---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Properties.IPropertyBag_1.TryCreateInstance.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Properties.IPropertyBag_1.TryCreateInstance.html"
source_sha256: 0234e0084889479eb3d3fb0585bf00ac0489d2c6b2663c550e98c40ec789729d
---

# [IPropertyBag<T0>](Unity.Properties.IPropertyBag_1.md).TryCreateInstance

## Declaration

```csharp
public bool TryCreateInstance(out TContainer instance);
```

### Parameters

| Parameter | Description |
| --- | --- |
| instance | When this method returns, contains the created instance, if type construction succeeded; otherwise, the default value for `TContainer`. |

### Returns

**bool**
`true` if a new instance of type `TContainer` was created; otherwise, `false`.

### Description

Tries to create a new instance of `TContainer`.
