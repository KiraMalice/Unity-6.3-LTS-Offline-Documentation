---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.PropertyDatabaseRecordKey.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.PropertyDatabaseRecordKey.html"
source_sha256: e7fed5be6c0cfd711ac59e3b87fc24d870a93472cf7e2396166201b9c4bbf4ab
---

# PropertyDatabaseRecordKey

struct in
UnityEditor.Search

## Declaration

```csharp

```

### Description

The key of a record that is stored in the [PropertyDatabase](Search.PropertyDatabase.md).

A key is a numerical value that represents a description of the property being stored in the [PropertyDatabase](Search.PropertyDatabase.md). It is composed of two parts, the document key and the property key.  
  
The document key represents what document owns the property, and the property key represents the property itself. For example, if you wish to store the size of a file, the file would be the document and the size would be the property. You can use any value for your documents, as long as it is consistent when storing multiple properties of a single document. You can also not use a document, in which case the document key will be 0.  
  
We provide multiple helper functions to help create record keys, see [PropertyDatabase.CreateRecordKey](Search.PropertyDatabase.CreateRecordKey.md), [PropertyDatabase.CreateDocumentKey](Search.PropertyDatabase.CreateDocumentKey.md) and [PropertyDatabase.CreatePropertyHash](Search.PropertyDatabase.CreatePropertyHash.md).

### Static Properties

| Property | Description |
| --- | --- |
| [size](Search.PropertyDatabaseRecordKey-size.md) | The size of the key, in bytes. |

### Properties

| Property | Description |
| --- | --- |
| [documentKey](Search.PropertyDatabaseRecordKey-documentKey.md) | The key of the document owning the property. |
| [propertyKey](Search.PropertyDatabaseRecordKey-propertyKey.md) | The key of the property. |

### Constructors

| Constructor | Description |
| --- | --- |
| [PropertyDatabaseRecordKey](Search.PropertyDatabaseRecordKey-ctor.md) | Constructs a new record key. |

### Public Methods

| Method | Description |
| --- | --- |
| [CompareTo](Search.PropertyDatabaseRecordKey.CompareTo.md) | Compares the record key to another record key. |
| [Equals](Search.PropertyDatabaseRecordKey.Equals.md) | Tests equality with another record key. |
| [GetHashCode](Search.PropertyDatabaseRecordKey.GetHashCode.md) | Gets the hashcode of the key. |

### Operators

| Operator | Description |
| --- | --- |
| [operator !=](Search.PropertyDatabaseRecordKey-operator_ne.md) | The not equal operator. |
| [operator <](Search.PropertyDatabaseRecordKey-operator_lt.md) | The less than operator. |
| [operator ==](Search.PropertyDatabaseRecordKey-operator_eq.md) | The equals operator. |
| [operator >](Search.PropertyDatabaseRecordKey-operator_gt.md) | The greater than operator. |
