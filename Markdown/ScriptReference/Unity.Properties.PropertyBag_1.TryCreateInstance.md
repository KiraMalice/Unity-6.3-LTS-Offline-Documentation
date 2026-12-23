---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Properties.PropertyBag_1.TryCreateInstance.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Properties.PropertyBag_1.TryCreateInstance.html"
source_sha256: 5c7bf405aa9eb4866ee3eff8e6dc862c681adf7b96f71bd4516c68ad20a34bd3
---

# [PropertyBag<T0>](Unity.Properties.PropertyBag_1.md).TryCreateInstance

## Declaration

```csharp
public bool TryCreateInstance(out TContainer instance);
```

### Parameters

| Parameter | Description |
| --- | --- |
| instance | When this method returns, contains the created instance, if type instantiation succeeded; otherwise, the default value for `TContainer`. |

### Returns

**bool**
`true` if a new instance of type `TContainer` was created; otherwise, `false`.

### Description

Tries to create a new instance of `TContainer`.
