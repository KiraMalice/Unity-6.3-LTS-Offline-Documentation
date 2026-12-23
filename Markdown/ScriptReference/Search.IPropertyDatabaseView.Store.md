---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.IPropertyDatabaseView.Store.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.IPropertyDatabaseView.Store.html"
source_sha256: 0a0f0e13dfff92ca9d650bb12889e62a0d0e351aca70309c5aff3945eedeb15f
---

# [IPropertyDatabaseView](Search.IPropertyDatabaseView.md).Store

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
using (var view = propertyDatabase.GetView())
{
    var stored = view.Store("path/to/my/asset", "m_Color", new Color(1, 0, 1));
    if (!stored)
        Debug.LogWarning("Property m_Color did not store.");
}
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
using (var view = propertyDatabase.GetView())
{
    var documentId = view.CreateDocumentKey("path/to/my/asset");
    var propertyHash = view.CreatePropertyHash("m_Size");
    var stored = view.Store(documentId, propertyHash, 42);
    if (!stored)
        Debug.LogWarning("Property m_Size did not store.");
}
```

Additional resources: [IPropertyDatabaseView.CreateDocumentKey](Search.IPropertyDatabaseView.CreateDocumentKey.md) and [IPropertyDatabaseView.CreatePropertyHash](Search.IPropertyDatabaseView.CreatePropertyHash.md).

---

## Declaration

```csharp

```

### Parameters

| Parameter | Description |
| --- | --- |
| recordKey | A record key. |
| value | The value of the property. |

### Returns

**void**
True if the store operation succeeded, false if not.

### Description

Stores a document property with a precomputed record key.

```csharp
// Store a property with an already computed record key.
using (var view = propertyDatabase.GetView())
{
    var recordKey = view.CreateRecordKey("path/to/my/asset", "prop1");
    var stored = view.Store(recordKey, 123);
    if (!stored)
        Debug.LogWarning("Property prop1 did not store.");
}
```

Additional resources: [IPropertyDatabaseView.CreateRecordKey](Search.IPropertyDatabaseView.CreateRecordKey.md).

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
using (var view = propertyDatabase.GetView())
{
    var stored = view.Store(view.CreatePropertyHash("documentPrefix"), "myDocs_");
    if (!stored)
        Debug.LogWarning("Property documentPrefix did not store.");
}
```

Additional resources: [IPropertyDatabaseView.CreatePropertyHash](Search.IPropertyDatabaseView.CreatePropertyHash.md).
