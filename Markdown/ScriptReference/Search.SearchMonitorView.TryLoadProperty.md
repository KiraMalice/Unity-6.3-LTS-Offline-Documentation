---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.SearchMonitorView.TryLoadProperty.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.SearchMonitorView.TryLoadProperty.html"
source_sha256: 64c2b3b3adf91b25e5999f018ec077b1b983853b7756518218f303fbbb3b6ff1
---

# [SearchMonitorView](Search.SearchMonitorView.md).TryLoadProperty

## Declaration

```csharp
public bool TryLoadProperty(ulong documentKey,
string propertyName,
out Search.PropertyDatabaseRecordKey recordKey,
out object value,
out string alias);
```

## Declaration

```csharp
public bool TryLoadProperty(Search.PropertyDatabaseRecordKey recordKey,
out object data);
```

### Parameters

| Parameter | Description |
| --- | --- |
| documentKey | Document id. |
| propertyName | Property name. |
| recordKey | Computed property key that can be used to do other load or store accesses. |
| value | Decoded propety value. |
| alias | Property alias if any. |
| data | Decoded propety value. |

### Returns

**bool**
Returns true if the property is found.

### Description

Loads a property if any.
