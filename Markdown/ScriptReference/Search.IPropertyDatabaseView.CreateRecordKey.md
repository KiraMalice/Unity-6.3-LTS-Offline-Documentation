---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.IPropertyDatabaseView.CreateRecordKey.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.IPropertyDatabaseView.CreateRecordKey.html"
source_sha256: 01bb47cff373627f0a0c9b42761e82ca30687d694610047b49d17ea6b46eddca
---

# [IPropertyDatabaseView](Search.IPropertyDatabaseView.md).CreateRecordKey

## Declaration

```csharp
public Search.PropertyDatabaseRecordKey CreateRecordKey(string documentId,
string propertyPath);
```

### Parameters

| Parameter | Description |
| --- | --- |
| documentId | A document identifier. |
| propertyPath | A property path or name. |

### Returns

**PropertyDatabaseRecordKey**
The record key.

### Description

Creates a record key from a document identifier and a property path.

Additional resources: [PropertyDatabaseRecordKey](Search.PropertyDatabaseRecordKey.md), [IPropertyDatabaseView.Store](Search.IPropertyDatabaseView.Store.md), [IPropertyDatabaseView.TryLoad](Search.IPropertyDatabaseView.TryLoad.md) and [IPropertyDatabaseView.Invalidate](Search.IPropertyDatabaseView.Invalidate.md).

---

## Declaration

```csharp
public Search.PropertyDatabaseRecordKey CreateRecordKey(string documentId,
Hash128 propertyHash);
```

### Parameters

| Parameter | Description |
| --- | --- |
| documentId | A document identifier. |
| propertyHash | A property hash. |

### Returns

**PropertyDatabaseRecordKey**
The record key.

### Description

Creates a record key from a document identifier and a property hash.

Additional resources: [PropertyDatabaseRecordKey](Search.PropertyDatabaseRecordKey.md), [IPropertyDatabaseView.CreatePropertyHash](Search.IPropertyDatabaseView.CreatePropertyHash.md), [IPropertyDatabaseView.Store](Search.IPropertyDatabaseView.Store.md), [IPropertyDatabaseView.TryLoad](Search.IPropertyDatabaseView.TryLoad.md) and [IPropertyDatabaseView.Invalidate](Search.IPropertyDatabaseView.Invalidate.md).

---

## Declaration

```csharp
public Search.PropertyDatabaseRecordKey CreateRecordKey(ulong documentKey,
Hash128 propertyPathHash);
```

### Parameters

| Parameter | Description |
| --- | --- |
| documentKey | A document key. |
| propertyPathHash | A property hash. |

### Returns

**PropertyDatabaseRecordKey**
The record key.

### Description

Creates a record key from a document key and a property hash.

Additional resources: [PropertyDatabaseRecordKey](Search.PropertyDatabaseRecordKey.md), [IPropertyDatabaseView.CreateDocumentKey](Search.IPropertyDatabaseView.CreateDocumentKey.md), [IPropertyDatabaseView.CreatePropertyHash](Search.IPropertyDatabaseView.CreatePropertyHash.md), [IPropertyDatabaseView.Store](Search.IPropertyDatabaseView.Store.md), [IPropertyDatabaseView.TryLoad](Search.IPropertyDatabaseView.TryLoad.md) and [IPropertyDatabaseView.Invalidate](Search.IPropertyDatabaseView.Invalidate.md).

---

## Declaration

```csharp
public Search.PropertyDatabaseRecordKey CreateRecordKey(string propertyPath);
```

### Parameters

| Parameter | Description |
| --- | --- |
| propertyPath | A property path or name. |

### Returns

**PropertyDatabaseRecordKey**
The record key.

### Description

Creates a record key from a property path.

The document identifier will be considered as null and the document key will be 0.  
  
Additional resources: [PropertyDatabaseRecordKey](Search.PropertyDatabaseRecordKey.md), [IPropertyDatabaseView.Store](Search.IPropertyDatabaseView.Store.md), [IPropertyDatabaseView.TryLoad](Search.IPropertyDatabaseView.TryLoad.md) and [IPropertyDatabaseView.Invalidate](Search.IPropertyDatabaseView.Invalidate.md).

---

## Declaration

```csharp
public Search.PropertyDatabaseRecordKey CreateRecordKey(Hash128 propertyHash);
```

### Parameters

| Parameter | Description |
| --- | --- |
| propertyHash | A property hash. |

### Returns

**PropertyDatabaseRecordKey**
The record key.

### Description

Creates a record key from a property hash.

The document identifier will be considered as null and the document key will be 0.  
  
Additional resources: [PropertyDatabaseRecordKey](Search.PropertyDatabaseRecordKey.md), [IPropertyDatabaseView.CreatePropertyHash](Search.IPropertyDatabaseView.CreatePropertyHash.md), [IPropertyDatabaseView.Store](Search.IPropertyDatabaseView.Store.md), [IPropertyDatabaseView.TryLoad](Search.IPropertyDatabaseView.TryLoad.md) and [IPropertyDatabaseView.Invalidate](Search.IPropertyDatabaseView.Invalidate.md).
