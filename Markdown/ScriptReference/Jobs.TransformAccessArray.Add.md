---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Jobs.TransformAccessArray.Add.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Jobs.TransformAccessArray.Add.html"
source_sha256: 38eea16088d9b4ff3005134404d3f9558153666d1bc6c06fc51f5debe45b5b3f
---

# [TransformAccessArray](Jobs.TransformAccessArray.md).Add

## Declaration

```csharp
public void Add(Transform transform);
```

### Parameters

| Parameter | Description |
| --- | --- |
| transform | Transform component to add. |

### Description

Add Transform to the end of the TransformAccessArray.

---

## Declaration

```csharp
public void Add(EntityId entityId);
```

### Parameters

| Parameter | Description |
| --- | --- |
| entityId | EntityId of Transform component to add. |

### Description

Add Transform by instance ID to the end of the TransformAccessArray.

---

## Declaration

```csharp
public void Add(TransformHandle transformHandle);
```

### Parameters

| Parameter | Description |
| --- | --- |
| transformHandle | TransformHandle reffering to transform to add. |

### Description

Add transform from TransformHandle to the end of the TransformAccessArray.
