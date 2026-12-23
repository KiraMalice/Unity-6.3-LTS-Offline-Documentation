---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Properties.IPropertyBag.Accept.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Properties.IPropertyBag.Accept.html"
source_sha256: 1ff029b2a4266735c8e41ba4ea1763818366b9e34e23bbcb33e06e505210062c
---

# [IPropertyBag](Unity.Properties.IPropertyBag.md).Accept

## Declaration

```csharp
public void Accept(Unity.Properties.ITypeVisitor visitor);
```

### Parameters

| Parameter | Description |
| --- | --- |
| visitor | The visitor being run. |

### Description

Call this method to invoke ITypeVisitor.Visit\_1 with the strongly typed container type.

---

## Declaration

```csharp
public void Accept(Unity.Properties.IPropertyBagVisitor visitor,
ref object container);
```

### Parameters

| Parameter | Description |
| --- | --- |
| visitor | The visitor to invoke the visit callback on. |
| container | The container being visited. |

### Description

Call this method to invoke IPropertyBagVisitor.Visit\_1 with the strongly typed container for the given object.
