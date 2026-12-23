---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Jobs.TransformAccessArray-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Jobs.TransformAccessArray-ctor.html"
source_sha256: 6d9e0c58eb955d95ce4f523ecc2350a399766943eb25b0a641971a244ff5bdea
---

# TransformAccessArray Constructor

## Declaration

```csharp
public TransformAccessArray(int capacity,
int desiredJobCount);
```

### Parameters

| Parameter | Description |
| --- | --- |
| capacity | The initial capacity of the array, representing the number of transforms it can hold before needing to resize its internal storage. |
| desiredJobCount | Desired job count. |

### Description

Construct a TransformAccessArray with enough memory allocated to hold the specified number of transforms, and with initial length of 0.

---

## Declaration

```csharp
public TransformAccessArray(Transform[] transforms,
int desiredJobCount);
```

### Parameters

| Parameter | Description |
| --- | --- |
| transforms | Array of Transform components to initially populate TransformAccessArray. |
| desiredJobCount | Desired job count. |

### Description

Construct a TransformAccessArray from a managed array of Transform components.

---

## Declaration

```csharp
public TransformAccessArray(NativeArray<TransformHandle> transformHandles,
int desiredJobCount);
```

### Parameters

| Parameter | Description |
| --- | --- |
| transformHandles | NativeArray of TransformHandles to initially populate TransformAccessArray |
| desiredJobCount | Desired job count. |

### Description

Construct a TransformAccessArray from a NativeArray of Transformhandles.
