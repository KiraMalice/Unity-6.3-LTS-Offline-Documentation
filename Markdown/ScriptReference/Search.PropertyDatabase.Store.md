---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.PropertyDatabase.Store.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.PropertyDatabase.Store.html"
source_sha256: 7888fe07330710bc2ecfdf852dcc64e56c3f7dad46a6b43440a57ea75f15b951
---

# [PropertyDatabase](Search.PropertyDatabase.md).Store

## Declaration

```csharp
public bool Store(string documentId,
string propertyPath,
object value);
```

### Parameters

| Parameter | Description |
| --- | --- |
| documentId | A document identifier. |
| propertyPath | A property path or name. |
| value | The value of the property. |

### Returns

**bool**
True if the store operation succeeded, false if not.

### Description

Stores a document property.

```csharp
// Store a property of a document, like a property of an asset.
var stored = propertyDatabase.Store("path/to/my/asset", "m_Color", new Color(1, 0, 1));
if (!stored)
    Debug.LogWarning("Property m_Color did not store.");
```

---

## Declaration

```csharp
public bool Store(ulong documentKey,
Hash128 propertyHash,
object value);
```

### Parameters

| Parameter | Description |
| --- | --- |
| documentKey | A document key. |
| propertyHash | A property hash. |
| value | The value of the property. |

### Returns

**bool**
True if the store operation succeeded, false if not.

### Description

Stores a document property with a precomputed document key and property hash.

```csharp
// Store a property of a document, with the document id and property hash already computed.
var documentId = PropertyDatabase.CreateDocumentKey("path/to/my/asset");
var propertyHash = PropertyDatabase.CreatePropertyHash("m_Size");
stored = propertyDatabase.Store(documentId, propertyHash, 42);
if (!stored)
    Debug.LogWarning("Property m_Size did not store.");
```

Additional resources: [PropertyDatabase.CreateDocumentKey](Search.PropertyDatabase.CreateDocumentKey.md) and [PropertyDatabase.CreatePropertyHash](Search.PropertyDatabase.CreatePropertyHash.md).

---

## Declaration

```csharp
public bool Store(ref Search.PropertyDatabaseRecordKey recordKey,
object value);
```

### Parameters

| Parameter | Description |
| --- | --- |
| recordKey | A record key. |
| value | The value of the property. |

### Returns

**bool**
True if the store operation succeeded, false if not.

### Description

Stores a document property with a precomputed record key.

```csharp
// Store a property with an already computed record key.
var recordKey = PropertyDatabase.CreateRecordKey("path/to/my/asset", "prop1");
stored = propertyDatabase.Store(recordKey, 123);
if (!stored)
    Debug.LogWarning("Property prop1 did not store.");
```

Additional resources: [PropertyDatabase.CreateRecordKey](Search.PropertyDatabase.CreateRecordKey.md).

---

## Declaration

```csharp
public bool Store(Hash128 propertyHash,
object value);
```

### Parameters

| Parameter | Description |
| --- | --- |
| propertyHash | A property hash. |
| value | The value of the property. |

### Returns

**bool**
True if the store operation succeeded, false if not.

### Description

Stores a property with a precomputed property hash.

The document identifier is considered null and the document key will be 0.

```csharp
// Store a property without any document.
stored = propertyDatabase.Store(PropertyDatabase.CreatePropertyHash("documentPrefix"), "myDocs_");
if (!stored)
    Debug.LogWarning("Property documentPrefix did not store.");
```

Additional resources: [PropertyDatabase.CreatePropertyHash](Search.PropertyDatabase.CreatePropertyHash.md).
