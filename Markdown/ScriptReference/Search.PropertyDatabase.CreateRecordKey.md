---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.PropertyDatabase.CreateRecordKey.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.PropertyDatabase.CreateRecordKey.html"
source_sha256: 3244902407dd515c9d41d996af9c06d84984b62ad8dfe41b32cfd19eee909105
---

# [PropertyDatabase](Search.PropertyDatabase.md).CreateRecordKey

## Declaration

```csharp
public static Search.PropertyDatabaseRecordKey CreateRecordKey(string documentId,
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

Additional resources: [PropertyDatabaseRecordKey](Search.PropertyDatabaseRecordKey.md), [PropertyDatabase.Store](Search.PropertyDatabase.Store.md), [PropertyDatabase.TryLoad](Search.PropertyDatabase.TryLoad.md) and [PropertyDatabase.Invalidate](Search.PropertyDatabase.Invalidate.md).

---

## Declaration

```csharp
public static Search.PropertyDatabaseRecordKey CreateRecordKey(string documentId,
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

Additional resources: [PropertyDatabaseRecordKey](Search.PropertyDatabaseRecordKey.md), [PropertyDatabase.CreatePropertyHash](Search.PropertyDatabase.CreatePropertyHash.md), [PropertyDatabase.Store](Search.PropertyDatabase.Store.md), [PropertyDatabase.TryLoad](Search.PropertyDatabase.TryLoad.md) and [PropertyDatabase.Invalidate](Search.PropertyDatabase.Invalidate.md).

---

## Declaration

```csharp
public static Search.PropertyDatabaseRecordKey CreateRecordKey(ulong documentKey,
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

Additional resources: [PropertyDatabaseRecordKey](Search.PropertyDatabaseRecordKey.md), [PropertyDatabase.CreateDocumentKey](Search.PropertyDatabase.CreateDocumentKey.md), [PropertyDatabase.CreatePropertyHash](Search.PropertyDatabase.CreatePropertyHash.md), [PropertyDatabase.Store](Search.PropertyDatabase.Store.md), [PropertyDatabase.TryLoad](Search.PropertyDatabase.TryLoad.md) and [PropertyDatabase.Invalidate](Search.PropertyDatabase.Invalidate.md).

---

## Declaration

```csharp
public static Search.PropertyDatabaseRecordKey CreateRecordKey(string propertyPath);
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
  
Additional resources: [PropertyDatabaseRecordKey](Search.PropertyDatabaseRecordKey.md), [PropertyDatabase.Store](Search.PropertyDatabase.Store.md), [PropertyDatabase.TryLoad](Search.PropertyDatabase.TryLoad.md) and [PropertyDatabase.Invalidate](Search.PropertyDatabase.Invalidate.md).

---

## Declaration

```csharp
public static Search.PropertyDatabaseRecordKey CreateRecordKey(Hash128 propertyHash);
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
  
Additional resources: [PropertyDatabaseRecordKey](Search.PropertyDatabaseRecordKey.md), [PropertyDatabase.CreatePropertyHash](Search.PropertyDatabase.CreatePropertyHash.md), [PropertyDatabase.Store](Search.PropertyDatabase.Store.md), [PropertyDatabase.TryLoad](Search.PropertyDatabase.TryLoad.md) and [PropertyDatabase.Invalidate](Search.PropertyDatabase.Invalidate.md).
