---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LazyLoadReference_1-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LazyLoadReference_1-ctor.html"
source_sha256: 8e50640e423911a1b2722d0d30dd5f5651f9d21f554ce2ed82705df8efce3ec3
---

# LazyLoadReference<T0> Constructor

## Declaration

```csharp
public LazyLoadReference<T0>(T asset);
```

## Declaration

```csharp
public LazyLoadReference<T0>(EntityId entityId);
```

### Parameters

| Parameter | Description |
| --- | --- |
| asset | The asset reference. |
| entityId | The asset EntityId. |

### Description

Construct a new LazyLoadReference.

Note that the signature which takes an asset reference may trigger loading the referenced object into memory if the object is not already loaded. The signature which takes an EntityId will never trigger a load.

---

## Declaration

```csharp
Obsolete 


public LazyLoadReference<T0>(int instanceID);
```

### Parameters

| Parameter | Description |
| --- | --- |
| instanceID | The asset instance id. |

### Description

Construct a new LazyLoadReference.

Note that the signature which takes an asset reference may trigger loading the referenced object into memory if the object is not already loaded. The signature which takes an instance id will never trigger a load.
