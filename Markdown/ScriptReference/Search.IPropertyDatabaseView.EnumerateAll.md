---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.IPropertyDatabaseView.EnumerateAll.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.IPropertyDatabaseView.EnumerateAll.html"
source_sha256: 6a2d1327ee6812856285348763ba45bda1c0b72ee13411205cdb749563f43a3b
---

# [IPropertyDatabaseView](Search.IPropertyDatabaseView.md).EnumerateAll

## Declaration

```csharp
public IEnumerable<IPropertyDatabaseRecord> EnumerateAll();
```

### Returns

**IEnumerable<IPropertyDatabaseRecord>**
An enumeration of all the records.

### Description

Enumerates all records stored in the [PropertyDatabase](Search.PropertyDatabase.md)

This function returns a sorted set of all the records store in the property database, volatile or not, sorted by their keys.  
  
Additional resources: [IPropertyDatabaseRecord](Search.IPropertyDatabaseRecord.md).
