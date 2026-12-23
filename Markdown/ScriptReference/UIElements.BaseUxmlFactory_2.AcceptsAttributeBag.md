---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.BaseUxmlFactory_2.AcceptsAttributeBag.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.BaseUxmlFactory_2.AcceptsAttributeBag.html"
source_sha256: dc185b53550f5eb281be8c8f346664db2fd33d1e2970582396ca97949db19a63
---

**Method group is Obsolete**

# [BaseUxmlFactory<T0,T1>](UIElements.BaseUxmlFactory_2.md).AcceptsAttributeBag

## Declaration

```csharp
Obsolete 


public bool AcceptsAttributeBag(UIElements.IUxmlAttributes bag,
UIElements.CreationContext cc);
```

### Parameters

| Parameter | Description |
| --- | --- |
| bag | The attribute bag. |

### Returns

**bool**
Always true.

### Description

Returns true.

By default, accepts any attribute bags. Override this function if you want to make specific checks on the attribute bag.
