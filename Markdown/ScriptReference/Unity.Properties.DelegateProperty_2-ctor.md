---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Properties.DelegateProperty_2-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Properties.DelegateProperty_2-ctor.html"
source_sha256: a8de44cda9ad11f95babed9c39aa92054b3021ffc36cebbb5b84dfe57fb17dd5
---

# DelegateProperty<T0,T1> Constructor

## Declaration

```csharp
public DelegateProperty<T0,T1>(string name,
PropertyGetter<TContainer,TValue> getter,
PropertySetter<TContainer,TValue> setter);
```

### Parameters

| Parameter | Description |
| --- | --- |
| name | The property name. |
| getter | The delegate to use when accessing the property value. |
| setter | The delegate to use when setting the property value. |

### Description

Initializes a new instance of the DelegateProperty\_2 class.
